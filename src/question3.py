"""UCS751 Assignment 2 - Question 3
Box-Muller, Poisson (multiplication of uniforms), Weibull inverse transform, Erlang convolution.
Run:  python3 question3.py
"""
import math
import random

U = [0.25, 0.60, 0.45, 0.72, 0.90, 0.55]

# ---------------- (a) Box-Muller -------------------------------------------
print("PART (a): Box-Muller")
u1, u2 = U[0], U[1]
r = math.sqrt(-2 * math.log(u1))
theta = 2 * math.pi * u2
z1, z2 = r * math.cos(theta), r * math.sin(theta)
print(f"R = sqrt(-2 ln U1) = sqrt(-2 ln {u1}) = {r:.4f};  theta = 2 pi U2 = {theta:.4f} rad ({math.degrees(theta):.1f} deg)")
print(f"Z1 = R cos(theta) = {z1:.4f}")
print(f"Z2 = R sin(theta) = {z2:.4f}")
mu, sigma = 50, math.sqrt(64)
print(f"N(50, 64): sigma = {sigma:.0f};  X = 50 + 8 Z")
print(f"X1 = 50 + 8({z1:.4f}) = {mu + sigma*z1:.4f}")
print(f"X2 = 50 + 8({z2:.4f}) = {mu + sigma*z2:.4f}")

# ---------------- (b) Poisson ----------------------------------------------
print("\nPART (b): Poisson, alpha = 1.5, threshold exp(-1.5) =", round(math.exp(-1.5), 4))
alpha = 1.5
threshold = math.exp(-alpha)
stream = U[2:]
n, P = 0, 1.0
for i, u in enumerate(stream, start=3):
    P *= u
    print(f"n = {n}: U({i}) = {u:.2f},  P = {P:.5f}  {'< ' if P < threshold else '>= '}{threshold:.4f}"
          f" -> {'STOP, N = ' + str(n) if P < threshold else 'continue'}")
    if P < threshold:
        break
    n += 1
print("Poisson variate N =", n)

# ---------------- (c) Weibull and Erlang ------------------------------------
print("\nPART (c): Weibull X = alpha (-ln(1-U))^(1/beta);  Erlang-k X = -(1/lambda) ln(U1 U2 ... Uk)")
def weibull(u, a, b):
    return a * (-math.log(1 - u)) ** (1 / b)
def erlang(us, lam):
    prod = 1.0
    for u in us:
        prod *= u
    return -math.log(prod) / lam      # a single logarithm

# Numerical illustration only (parameters chosen by me, not from the assignment):
print("Illustration: Weibull(alpha=2, beta=1.5) with U = 0.25, 0.60:",
      [round(weibull(u, 2, 1.5), 4) for u in (0.25, 0.60)])
print("Illustration: Erlang-3 (lambda = 0.5) using U(1..3) =", U[:3], "->", round(erlang(U[:3], 0.5), 4))

# Sanity checks by simulation (means): Weibull mean = alpha*Gamma(1+1/beta); Erlang mean = k/lambda
rng = random.Random(751)
N = 200000
wm = sum(weibull(rng.random(), 2, 1.5) for _ in range(N)) / N
em = sum(erlang([rng.random() for _ in range(3)], 0.5) for _ in range(N)) / N
print(f"Check Weibull(2,1.5) mean: simulated {wm:.4f}, theory {2*math.gamma(1+1/1.5):.4f}")
print(f"Check Erlang(3, 0.5) mean: simulated {em:.4f}, theory {3/0.5:.4f}")
