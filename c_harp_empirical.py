r"""
HARP empirical bridge: compute Î_M and σ²_C from the actual 93-actor x 84-quarter
panel, compare against the MDL/BIC threshold, and check whether the seamqi
predictions hold on real data.

Strategy:
1. Load HARP experiment_a1 intensities (93 actors x 84 quarters; see
   `../../../../../harp/data/intensities/experiment_a1_intensities.parquet`).
2. Pick partitions (LOC, REM) of varying sizes.
3. For each partition:
   a. Stack (Y_t, Y_{t-1}) into T-1 pairs.
   b. Fit restricted regression Y_REM,t = M_R Y_REM,t-1 + ε_R; estimate Σ_R.
   c. Fit joint regression Y_REM,t = M_J [Y_LOC,t-1; Y_REM,t-1] + ε_J; estimate Σ_J.
   d. Compute empirical Î_M = (1/2) log[det Σ_R / det Σ_J],
      empirical σ²_C = (1/K_REM) tr(Σ_R − Σ_J),
      empirical Δ R² = 1 - tr(Σ_J) / tr(Σ_R) per actor.
   e. Compare against MDL threshold (K_LOC · K_REM · log N) / (2N).
4. Vary partition strategy: macros vs firms; by sector; random subsamples.
5. Report which partitions favour LHAW saturation under BIC vs which do not.

This is a sanity check, not a re-estimation of the HARP paper's
mixture-architecture finding. The goal is to see whether σ²_C and Î_M
behave sensibly on real data and where the MDL threshold places this panel.
"""

import json
import pandas as pd
import numpy as np

HARP_DIR = r"C:\Users\olegr\PycharmProjects\harp"


def load_panel():
    """Load HARP a1 intensities; restrict to common window 2010-2024 to maximise
    actors with full coverage."""
    df = pd.read_parquet(rf"{HARP_DIR}\data\intensities\experiment_a1_intensities.parquet")
    Y = df.pivot(index='actor_id', columns='period', values='intensity_value')
    # Restrict to 2010Q3-2025Q4 — period span where >=80 actors covered each quarter
    Y = Y.loc[:, '2010-07-01':]
    # Keep only actors with full coverage in this window
    full_cov = Y.count(axis=1) == Y.shape[1]
    Y = Y.loc[full_cov]
    # Cross-sectionally standardize each actor's series so variances are
    # comparable across actor types (intensities are already normalised but
    # to different scales for layer 0 vs layer 2 actors).
    Y = (Y.subtract(Y.mean(axis=1), axis=0)).divide(Y.std(axis=1, ddof=1), axis=0)
    print(f"Panel after window+coverage filter: {Y.shape[0]} actors x {Y.shape[1]} periods")
    return Y


def load_registry():
    with open(rf"{HARP_DIR}\data\registries\experiment_a1_registry.json") as f:
        reg = json.load(f)
    return pd.DataFrame(reg['actors']).set_index('actor_id')


def partition_actors(Y, registry, strategy='macro_vs_firm'):
    """Return (LOC_actors, REM_actors) lists for a given partition strategy."""
    actors = list(Y.index)
    reg_sub = registry.loc[[a for a in actors if a in registry.index]]
    if strategy == 'macro_vs_firm':
        # LOC = layer 0 + 1 (macros, banks, etc); REM = layer 2 (firms)
        loc = reg_sub[reg_sub['layer'].isin([0, 1])].index.tolist()
        rem = reg_sub[reg_sub['layer'] == 2].index.tolist()
    elif strategy == 'firm_vs_macro':
        rem = reg_sub[reg_sub['layer'].isin([0, 1])].index.tolist()
        loc = reg_sub[reg_sub['layer'] == 2].index.tolist()
    elif strategy == 'random_small':
        rng = np.random.default_rng(20260608)
        idx = rng.permutation(len(actors))
        loc = [actors[i] for i in idx[:5]]
        rem = [actors[i] for i in idx[5:25]]  # 20 REM
    elif strategy == 'random_medium':
        rng = np.random.default_rng(20260609)
        idx = rng.permutation(len(actors))
        loc = [actors[i] for i in idx[:10]]
        rem = [actors[i] for i in idx[10:40]]  # 30 REM
    elif strategy == 'sector_split_energy_vs_industrials':
        energy = reg_sub[reg_sub['sector'] == 'energy'].index.tolist()
        ind = reg_sub[reg_sub['sector'] == 'industrials'].index.tolist()
        loc = energy[:5]
        rem = ind[:5]
    else:
        raise ValueError(strategy)
    # Filter to actors in panel
    loc = [a for a in loc if a in Y.index]
    rem = [a for a in rem if a in Y.index]
    return loc, rem


def empirical_bridge(Y, loc_actors, rem_actors, ridge=1e-3):
    """Compute empirical Î_M, σ²_C, Δ R², MDL threshold for the partition."""
    K_loc = len(loc_actors)
    K_rem = len(rem_actors)
    if K_loc == 0 or K_rem == 0:
        return None

    # Y is actors x periods
    Y_loc = Y.loc[loc_actors].values  # K_loc x T
    Y_rem = Y.loc[rem_actors].values  # K_rem x T
    T = Y.shape[1]

    # Build past-target pairs: t=2..T (1-indexed)
    Y_rem_t = Y_rem[:, 1:]    # K_rem x (T-1) — present-REM
    Y_rem_tm1 = Y_rem[:, :-1] # K_rem x (T-1) — past-REM
    Y_loc_tm1 = Y_loc[:, :-1] # K_loc x (T-1) — past-LOC

    N = T - 1

    # Restricted regression: Y_rem_t = M_R · Y_rem_tm1 + ε_R
    X_R = Y_rem_tm1  # K_rem x N
    # OLS with optional ridge: M_R = Y_rem_t @ X_R.T @ (X_R X_R^T + ridge I)^{-1}
    XXt_R = X_R @ X_R.T + ridge * np.eye(K_rem)
    YXt_R = Y_rem_t @ X_R.T
    M_R = YXt_R @ np.linalg.inv(XXt_R)
    eps_R = Y_rem_t - M_R @ X_R  # K_rem x N residuals
    Sigma_R = eps_R @ eps_R.T / N

    # Joint regression: Y_rem_t = M_J · [Y_loc_tm1; Y_rem_tm1] + ε_J
    X_J = np.vstack([Y_loc_tm1, Y_rem_tm1])  # (K_loc + K_rem) x N
    K_total = K_loc + K_rem
    XXt_J = X_J @ X_J.T + ridge * np.eye(K_total)
    YXt_J = Y_rem_t @ X_J.T
    M_J = YXt_J @ np.linalg.inv(XXt_J)
    eps_J = Y_rem_t - M_J @ X_J
    Sigma_J = eps_J @ eps_J.T / N

    # Symmetric / PSD
    Sigma_R = 0.5 * (Sigma_R + Sigma_R.T)
    Sigma_J = 0.5 * (Sigma_J + Sigma_J.T)

    # Add a tiny floor for numerical stability of log det
    floor = 1e-12 * np.eye(K_rem)
    Sigma_R_pd = Sigma_R + floor
    Sigma_J_pd = Sigma_J + floor

    # Î_M
    sign_R, logdet_R = np.linalg.slogdet(Sigma_R_pd)
    sign_J, logdet_J = np.linalg.slogdet(Sigma_J_pd)
    if sign_R <= 0 or sign_J <= 0:
        return None
    I_M_hat = 0.5 * (logdet_R - logdet_J)

    # σ²_C (per-actor)
    sigma_C_sq = float(np.trace(Sigma_R - Sigma_J)) / K_rem

    # Δ R² per-actor: mean over REM actors
    var_total_per = Y_rem_t.var(axis=1, ddof=1)  # per-actor total variance of target
    res_R_per = np.diag(Sigma_R)
    res_J_per = np.diag(Sigma_J)
    R2_R = 1 - res_R_per / np.where(var_total_per > 1e-12, var_total_per, 1e-12)
    R2_J = 1 - res_J_per / np.where(var_total_per > 1e-12, var_total_per, 1e-12)
    delta_R2 = float(np.mean(R2_J - R2_R))

    # MDL/BIC threshold
    threshold = K_loc * K_rem * np.log(N) / (2 * N)
    prefer_LHAW = I_M_hat < threshold

    return {
        'K_loc': K_loc, 'K_rem': K_rem, 'N': N,
        'I_M_hat': float(I_M_hat),
        'sigma_C_sq': sigma_C_sq,
        'delta_R2': delta_R2,
        'threshold': float(threshold),
        'prefer_LHAW': bool(prefer_LHAW),
        'logdet_R': float(logdet_R),
        'logdet_J': float(logdet_J),
        '2N_I_M': float(2 * N * I_M_hat),
        'penalty_logN': float(K_loc * K_rem * np.log(N)),
    }


def main():
    Y = load_panel()
    reg = load_registry()

    strategies = [
        'macro_vs_firm',
        'firm_vs_macro',
        'random_small',
        'random_medium',
        'sector_split_energy_vs_industrials',
    ]

    print(f"\n{'strategy':40s}  {'K_loc':>6s}  {'K_rem':>6s}  {'N':>4s}  "
          f"{'Î_M':>10s}  {'thresh':>10s}  {'σ²_C':>8s}  {'ΔR²':>8s}  {'2NÎ_M':>10s}  "
          f"{'penalty':>10s}  pref")
    print("-" * 130)

    for strat in strategies:
        loc, rem = partition_actors(Y, reg, strat)
        if not loc or not rem:
            print(f"{strat:40s}  (no actors after filter)")
            continue
        res = empirical_bridge(Y, loc, rem)
        if res is None:
            print(f"{strat:40s}  (numerical failure)")
            continue
        print(f"{strat:40s}  {res['K_loc']:>6d}  {res['K_rem']:>6d}  {res['N']:>4d}  "
              f"{res['I_M_hat']:>10.4f}  {res['threshold']:>10.4f}  "
              f"{res['sigma_C_sq']:>8.4f}  {res['delta_R2']:>8.4f}  "
              f"{res['2N_I_M']:>10.2f}  {res['penalty_logN']:>10.2f}  "
              f"{'LHAW' if res['prefer_LHAW'] else 'free'}")

    # Also do a sweep over K_loc keeping K_rem balanced
    print(f"\n--- Sweep: K_loc varies with random partitions of fixed total ---")
    rng = np.random.default_rng(20260610)
    print(f"\n{'K_loc':>6s}  {'K_rem':>6s}  {'N':>4s}  {'Î_M':>10s}  {'thresh':>10s}  "
          f"{'σ²_C':>8s}  {'ΔR²':>8s}  pref")
    print("-" * 90)
    actors = list(Y.index)
    for K_loc_target in [2, 5, 10, 15, 20, 25, 30, 40]:
        K_rem_target = min(40, max(10, 50 - K_loc_target))
        sub_actors = rng.choice(actors, size=K_loc_target + K_rem_target, replace=False)
        loc = list(sub_actors[:K_loc_target])
        rem = list(sub_actors[K_loc_target:])
        res = empirical_bridge(Y, loc, rem)
        if res is None:
            continue
        print(f"{res['K_loc']:>6d}  {res['K_rem']:>6d}  {res['N']:>4d}  "
              f"{res['I_M_hat']:>10.4f}  {res['threshold']:>10.4f}  "
              f"{res['sigma_C_sq']:>8.4f}  {res['delta_R2']:>8.4f}  "
              f"{'LHAW' if res['prefer_LHAW'] else 'free'}")

    # Robustness: bootstrap over random partitions
    print(f"\n--- Bootstrap: K_loc=10, K_rem=20, 30 random partitions ---")
    rng2 = np.random.default_rng(20260611)
    results = []
    for _ in range(30):
        sub = rng2.choice(actors, size=30, replace=False)
        loc = list(sub[:10]); rem = list(sub[10:])
        res = empirical_bridge(Y, loc, rem)
        if res is not None:
            results.append(res)
    Ihats = [r['I_M_hat'] for r in results]
    sigmas = [r['sigma_C_sq'] for r in results]
    dR2s = [r['delta_R2'] for r in results]
    pref = [r['prefer_LHAW'] for r in results]
    threshold = results[0]['threshold']  # same for fixed K_loc, K_rem, N
    print(f"  Î_M:    median={np.median(Ihats):.3f}  mean={np.mean(Ihats):.3f}  "
          f"min={min(Ihats):.3f}  max={max(Ihats):.3f}  threshold={threshold:.3f}")
    print(f"  σ²_C:   median={np.median(sigmas):.4f}  mean={np.mean(sigmas):.4f}")
    print(f"  ΔR²:    median={np.median(dR2s):.4f}  mean={np.mean(dR2s):.4f}")
    print(f"  LHAW preferred under BIC: {sum(pref)}/{len(pref)} ({100*sum(pref)/len(pref):.0f}%)")


if __name__ == '__main__':
    main()
