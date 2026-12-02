"""UCS751 Assignment 2 - Question 2
Chi-square uniformity test and runs up-and-down test for N = 20 numbers.
Run:  python3 question2.py
"""
import math

data = [0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82,
        0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28]
N = len(data)

# ---------------- (a) Chi-square -------------------------------------------
print("PART (a): Chi-square uniformity test, n = 4 classes, alpha = 0.05")
print("H0: the numbers are Uniform(0,1);  H1: they are not")
n_classes = 4
width = 1 / n_classes
observed = [0] * n_classes
for x in data:
    k = min(int(x / width), n_classes - 1)       # last class includes 1.0
    observed[k] += 1
expected = N / n_classes
chi2 = 0.0
print(f"{'Interval':<14}{'O':>4}{'E':>6}{'(O-E)^2/E':>11}")
for k in range(n_classes):
    lo, hi = k * width, (k + 1) * width
    term = (observed[k] - expected) ** 2 / expected
    chi2 += term
    br = "]" if k == n_classes - 1 else ")"
    print(f"[{lo:.2f},{hi:.2f}{br:<2}{observed[k]:>4}{expected:>6.1f}{term:>11.4f}")
print(f"chi2_0 = {chi2:.4f};  critical chi2(0.05, 3) = 7.815")
print("Decision:", "Fail to reject H0" if chi2 <= 7.815 else "Reject H0")

# ---------------- (b) Runs up and down -----------------------------------
print("\nPART (b): Runs up-and-down test, alpha = 0.05")
print("H0: the numbers are independent;  H1: they are not")
signs = ['+' if data[i + 1] > data[i] else '-' for i in range(N - 1)]
print("Signs (", len(signs), "of them ):", ' '.join(signs))
runs = 1 + sum(1 for i in range(1, len(signs)) if signs[i] != signs[i - 1])
mu = (2 * N - 1) / 3
var = (16 * N - 29) / 90
z0 = (runs - mu) / math.sqrt(var)
print(f"Number of runs a = {runs}")
print(f"mu_a = (2N-1)/3 = {mu:.4f};  sigma_a^2 = (16N-29)/90 = {var:.4f};  sigma_a = {math.sqrt(var):.4f}")
print(f"Z0 = (a - mu_a)/sigma_a = ({runs} - {mu:.4f})/{math.sqrt(var):.4f} = {z0:.4f}")
print(f"|Z0| = {abs(z0):.4f} vs z(0.025) = 1.96 ->",
      "Fail to reject H0" if abs(z0) <= 1.96 else "Reject H0")
