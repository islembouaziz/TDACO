import numpy as np
import random

# ============================================================
#  EXERCICE 1 : TSP — 4 villes A, B, C, D
#  AB=6, AC=5, AD=8, BC=4, BD=4, CD=5
# ============================================================
print("=" * 70)
print("EXERCICE 1 — TSP par ACO  (4 villes)")
print("=" * 70)

distances = np.array([
    [0, 6, 5, 8],
    [6, 0, 4, 4],
    [5, 4, 0, 5],
    [8, 4, 5, 0]
], dtype=float)

cities = ['A', 'B', 'C', 'D']
n = 4

def aco_tsp(dist, alpha, beta, tau0, Q, rho, n_ants=4, n_iter=2, seed=42):
    random.seed(seed); np.random.seed(seed)
    n = len(dist)
    tau = np.full((n, n), tau0)

    # Heuristique η(i,j) = 1/d(i,j)
    eta = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                eta[i, j] = 1.0 / dist[i, j]

    print(f"\nConfig: α={alpha}, β={beta}, τ₀={tau0}, Q={Q}, ρ={rho}")
    print(f"τ initiales = {tau0} sur toutes les arêtes\n")

    best_tour, best_len = None, float('inf')

    for it in range(n_iter):
        print(f"--- Itération {it+1} ---")
        tours, lengths = [], []

        for ant in range(n_ants):
            visited = [False] * n
            start = ant % n
            tour = [start]; visited[start] = True

            for _ in range(n - 1):
                cur = tour[-1]
                probs, cands = [], []
                for j in range(n):
                    if not visited[j]:
                        p = (tau[cur, j]**alpha) * (eta[cur, j]**beta)
                        probs.append(p); cands.append(j)
                total = sum(probs)
                probs = [p/total for p in probs]
                nxt = np.random.choice(cands, p=probs)
                tour.append(nxt); visited[nxt] = True

            tour.append(tour[0])
            L = sum(dist[tour[i], tour[i+1]] for i in range(len(tour)-1))
            tours.append(tour); lengths.append(L)
            print(f"  Fourmi {ant+1}: {'-'.join(cities[c] for c in tour)} → L={L}")

        # Évaporation + dépôt
        tau = (1 - rho) * tau
        dtau = np.zeros((n, n))
        for ant in range(n_ants):
            t, L = tours[ant], lengths[ant]
            for i in range(len(t)-1):
                dtau[t[i], t[i+1]] += Q/L
                dtau[t[i+1], t[i]]   += Q/L
        tau += dtau

        idx = np.argmin(lengths)
        if lengths[idx] < best_len:
            best_len = lengths[idx]; best_tour = tours[idx]

        print(f"  Meilleure: {'-'.join(cities[c] for c in best_tour)} = {best_len}")
        print(f"  τ(A,B)={tau[0,1]:.4f}  τ(A,C)={tau[0,2]:.4f}  τ(A,D)={tau[0,3]:.4f}\n")

    return best_tour, best_len

configs = [
    (1, 1, 1, 20, 1e-3, "(a)"),
    (1, 5, 1, 20, 1e-2, "(b)"),
    (5, 1, 1, 20, 1e-1, "(c)"),
]

for alpha, beta, tau0, Q, rho, label in configs:
    print(f"\n{'─'*50}\nConfiguration {label}\n{'─'*50}")
    tour, length = aco_tsp(distances, alpha, beta, tau0, Q, rho)
    print(f"  → Résultat: {'-'.join(cities[c] for c in tour)} = {length}")


# ============================================================
#  EXERCICE 2 : Sac à dos 0/1 par ACO
#  Crédits: [8,5,2,7,4]   Heures: [24,20,30,40,12]   C=50
# ============================================================
print("\n" + "=" * 70)
print("EXERCICE 2 — Sac à dos 0/1 par ACO")
print("=" * 70)

credits = [8, 5, 2, 7, 4]
hours   = [24, 20, 30, 40, 12]
C       = 50
nm      = 5

ratios = [h/c for h, c in zip(hours, credits)]
print(f"Ratios h/c : {[f'{r:.4f}' for r in ratios]}")

# Matrice d(i,j) = |h_i/c_i - h_j/c_j| + 1
d = np.zeros((nm, nm))
for i in range(nm):
    for j in range(nm):
        d[i, j] = abs(ratios[i] - ratios[j]) + 1

print("\nMatrice d(i,j):")
print(np.round(d, 4))

# ── Question (b) : Probabilités après le module 1 ──────────────
print("\n" + "─" * 50)
print("QUESTION (b) — Probabilités P(1→j), α=β=τ₀=2")
print("─" * 50)

alpha2, beta2, tau0_2 = 2, 2, 2
tau2  = np.full((nm, nm), tau0_2)
eta2  = np.zeros((nm, nm))
for i in range(nm):
    for j in range(nm):
        if i != j:
            eta2[i, j] = 1.0 / d[i, j]

cur = 0          # module 1 (index 0)
rest = [1, 2, 3, 4]  # modules 2,3,4,5

nums = []
print(f"\n{'Module':<10}{'d(1,j)':<10}{'η(1,j)':<12}{'τ^α·η^β':<12}")
for j in rest:
    val = (tau2[cur, j]**alpha2) * (eta2[cur, j]**beta2)
    nums.append(val)
    print(f"  {j+1:<8}{d[cur,j]:<10.4f}{eta2[cur,j]:<12.4f}{val:<12.4f}")

S = sum(nums)
print(f"\nSomme Σ = {S:.4f}\n")
print(f"{'Module':<10}{'Probabilité':<15}{'%':<10}")
for i, j in enumerate(rest):
    p = nums[i] / S
    print(f"  P(1→{j+1})   {p:<15.4f}{p*100:.2f}%")

# ── Question (c) : Phéromone sur arête 1-2 ─────────────────────
print("\n" + "─" * 50)
print("QUESTION (c) — Δτ(1,2) si la fourmi prend le module 2")
print("─" * 50)

sol_c = credits[0] + credits[1]   # 8 + 5 = 13
sol_h = hours[0]   + hours[1]     # 24 + 20 = 44 ≤ 50 ✓
print(f"Solution partielle {{1,2}} : crédits={sol_c}, heures={sol_h}")
print(f"Δτ(1,2) = Q / f(x) = Q / {sol_c}")
for Qv in [1, 20]:
    print(f"   Si Q={Qv}  →  Δτ = {Qv/sol_c:.4f}")

# ── ACO complet pour le sac à dos ──────────────────────────────
print("\n" + "─" * 50)
print("ACO Sac à dos — Exécution (20 itérations)")
print("─" * 50)

def aco_knapsack(credits, hours, C, d_mat,
                 alpha=2, beta=2, tau0=2, Q=1, rho=0.1,
                 n_ants=10, n_iter=20, seed=42):
    random.seed(seed); np.random.seed(seed)
    nm = len(credits)
    tau = np.full((nm+1, nm+1), tau0)   # nœud 0 = départ

    eta = np.zeros((nm+1, nm+1))
    for i in range(1, nm+1):
        for j in range(1, nm+1):
            if i != j:
                eta[i, j] = 1.0 / d_mat[i-1, j-1]
        eta[0, i] = 1.0

    best_sol, best_cr = None, 0

    for it in range(n_iter):
        sols, crs = [], []
        for _ in range(n_ants):
            selected, used_h, cur = [], 0, 0
            avail = list(range(1, nm+1))
            while avail:
                probs, cands = [], []
                for j in avail:
                    if used_h + hours[j-1] <= C:
                        p = (tau[cur, j]**alpha) * (eta[cur, j]**beta)
                        probs.append(p); cands.append(j)
                if not cands: break
                tot = sum(probs)
                nxt = np.random.choice(cands, p=[p/tot for p in probs])
                selected.append(nxt); used_h += hours[nxt-1]
                cur = nxt; avail.remove(nxt)
            cr = sum(credits[m-1] for m in selected)
            sols.append(selected); crs.append(cr)

        tau = (1-rho)*tau
        dt = np.zeros((nm+1, nm+1))
        for s, cr in zip(sols, crs):
            if cr > 0:
                prev = 0
                for m in s:
                    dt[prev, m] += Q/cr; dt[m, prev] += Q/cr
                    prev = m
        tau += dt

        idx = np.argmax(crs)
        if crs[idx] > best_cr:
            best_cr = crs[idx]; best_sol = sols[idx]

        if (it+1) % 5 == 0 or it == 0:
            h_used = sum(hours[m-1] for m in best_sol)
            print(f"  It {it+1:2d}: modules={best_sol}  "
                  f"crédits={best_cr}  heures={h_used}")

    return best_sol, best_cr

best, bcr = aco_knapsack(credits, hours, C, d,
                          alpha=2, beta=2, tau0=2, Q=1,
                          rho=0.1, n_ants=10, n_iter=20)
hu = sum(hours[m-1] for m in best)
print(f"\n✅ Meilleure solution ACO : modules {best}")
print(f"   Crédits = {bcr}, Heures = {hu}/{C}")

# Vérification par énumération exhaustive
print("\nOptimum exact (énumération 2⁵=32) :")
bopt, bopt_sol = 0, None
for mask in range(2**nm):
    sol = [i+1 for i in range(nm) if mask & (1<<i)]
    h = sum(hours[i-1] for i in sol)
    c = sum(credits[i-1] for i in sol)
    if h <= C and c > bopt:
        bopt = c; bopt_sol = sol
print(f"  Modules {bopt_sol} → {bopt} crédits, "
      f"{sum(hours[i-1] for i in bopt_sol)}h")