"""UCS751 Assignment 2 - Question 5
(a) Batch-means confidence interval; (b) antithetic variates (proof is in the solutions file,
here checked numerically). Part (c) is theory.
Run:  python3 question5.py
"""
import math
import random

# ---------------- (a) Batch means ---------------------------------------------
batch = [3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1]
k = len(batch)
t_crit = 2.365                                    # t(7, 0.975), given
mean = sum(batch) / k
ss = sum((b - mean) ** 2 for b in batch)
s2 = ss / (k - 1)
s = math.sqrt(s2)
half = t_crit * s / math.sqrt(k)
print("PART (a): 95% CI by batch means")
print(f"k = {k}, grand mean = {sum(batch)}/{k} = {mean:.4f}")
print("Deviations:", [round(b - mean, 2) for b in batch])
print(f"Sum of squared deviations = {ss:.4f}")
print(f"s^2 = {ss:.4f}/{k-1} = {s2:.5f};  s = {s:.5f}")
print(f"Half-width = t s/sqrt(k) = {t_crit} x {s:.5f}/{math.sqrt(k):.5f} = {half:.4f}")
print(f"95% CI: {mean:.4f} +/- {half:.4f} = ({mean-half:.4f}, {mean+half:.4f}) minutes")

# ---------------- (b) Antithetic variates -----------------------------------
# Numerical check of Var[(X1+X2)/2] = (sigma^2/2)(1+rho) with g(U) = exp(U) (monotone).
rng = random.Random(751)
n = 200000
g = math.exp
X1 = [g(rng.random()) for _ in range(n)]
# Antithetic partner is built from 1-U with the SAME U
us = [rng.random() for _ in range(n)]
A = [g(u) for u in us]
B = [g(1 - u) for u in us]
def mean_(x): return sum(x) / len(x)
def var_(x):
    m = mean_(x); return sum((v - m) ** 2 for v in x) / (len(x) - 1)
def cov_(x, y):
    mx, my = mean_(x), mean_(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (len(x) - 1)
sig2 = (var_(A) + var_(B)) / 2
rho = cov_(A, B) / math.sqrt(var_(A) * var_(B))
pair = [(a + b) / 2 for a, b in zip(A, B)]
print("\nPART (b): Antithetic check with g(U) = exp(U), U ~ U(0,1)  (my own illustration)")
print(f"sigma^2 = {sig2:.5f}, rho = {rho:.5f}")
print(f"Var of antithetic pair average (direct)      = {var_(pair):.6f}")
print(f"Formula (sigma^2/2)(1 + rho)                 = {sig2/2*(1+rho):.6f}")
print(f"Var of average of 2 independent runs         = {sig2/2:.6f}  (sigma^2/2)")
print(f"Variance reduction factor                    = {(sig2/2)/var_(pair):.1f}x")
