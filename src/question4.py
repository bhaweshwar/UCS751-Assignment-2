"""UCS751 Assignment 2 - Question 4
(a) Moore-machine parking ticket dispenser; (c) one Nagel-Schreckenberg update step.
Part (b) is theory (see the solutions file).
Run:  python3 question4.py
"""
import random

# ---------------- (a) Moore machine ------------------------------------------
Q = ["q0", "q5", "q10", "q15", "q20", "q25"]          # state = rupees inserted so far
Sigma = [5, 10]
delta = {("q0", 5): "q5",   ("q0", 10): "q10",
         ("q5", 5): "q10",  ("q5", 10): "q15",
         ("q10", 5): "q15", ("q10", 10): "q20",
         ("q15", 5): "q20", ("q15", 10): "q25"}
# After a pass is issued (q20 / q25) the machine resets; the next coin is treated as from q0
for s in ("q20", "q25"):
    delta[(s, 5)] = delta[("q0", 5)]
    delta[(s, 10)] = delta[("q0", 10)]
output = {"q0": "-", "q5": "Rs 5 credited", "q10": "Rs 10 credited", "q15": "Rs 15 credited",
          "q20": "Dispense pass", "q25": "Dispense pass + return Rs 5"}
F = ["q20", "q25"]
print("M = (Q, Sigma, delta, q0, F)")
print("Q =", Q, "\nSigma =", Sigma, "\nq0 = q0 \nF =", F)
print(f"\n{'State':<6}{'Input Rs5':>10}{'Input Rs10':>12}   Output (Moore: depends on state only)")
for s in Q:
    print(f"{s:<6}{delta[(s,5)]:>10}{delta[(s,10)]:>12}   {output[s]}")

def run(coins):
    s = "q0"; log = []
    for c in coins:
        s = delta[(s, c)]
        log.append((c, s, output[s]))
        if s in F:
            break
    return log
print("\nExample runs:")
for coins in ([10, 10], [5, 5, 10], [5, 10, 10], [10, 5, 10]):
    print("  coins", coins, "->", run(coins))

# ---------------- (c) Nagel-Schreckenberg one step -------------------------
L, vmax, p = 12, 4, 0.25
pos = [1, 5, 9]
vel = [3, 2, 4]
dawdle = [False, True, False]        # assignment: only the 2nd vehicle dawdles
print("\nPART (c): Nagel-Schreckenberg, L = 12, vmax = 4, p = 0.25")
print("Initial positions:", pos, " speeds:", vel)

# gaps: number of empty cells to the vehicle ahead (periodic road)
def gaps(pos):
    n = len(pos)
    return [(pos[(i + 1) % n] - pos[i] - 1) % L for i in range(n)]

g = gaps(pos)
print("Gaps ahead:", g)
v1 = [min(v + 1, vmax) for v in vel]
print("1) Acceleration  v = min(v+1, vmax):", v1)
v2 = [min(v, gap) for v, gap in zip(v1, g)]
print("2) Braking       v = min(v, gap)   :", v2)
v3 = [max(v - 1, 0) if d else v for v, d in zip(v2, dawdle)]
print("3) Randomisation (vehicle 2 dawdles):", v3)
new_pos = [(x + v) % L for x, v in zip(pos, v3)]
print("4) Motion        x = (x + v) mod 12 :", new_pos)
print("Final state: positions", new_pos, "speeds", v3)

# Short stochastic demonstration of why randomisation matters (my own illustration)
def mean_speed(p, cars=30, length=100, steps=500, seed=5):
    rng = random.Random(seed)
    xs = sorted(rng.sample(range(length), cars)); vs = [0] * cars
    total = 0
    for t in range(steps):
        n = len(xs)
        gp = [(xs[(i + 1) % n] - xs[i] - 1) % length for i in range(n)]
        vs = [min(min(v + 1, vmax), g) for v, g in zip(vs, gp)]
        vs = [max(v - 1, 0) if rng.random() < p else v for v in vs]
        xs = [(x + v) % length for x, v in zip(xs, vs)]
        order = sorted(range(n), key=lambda i: xs[i])
        xs = [xs[i] for i in order]; vs = [vs[i] for i in order]
        if t >= 100:
            total += sum(vs) / n
    return total / (steps - 100)
print("\nIllustration (100 cells, 30 cars, 500 steps, density 0.30):")
print(f"  p = 0.00 -> mean speed {mean_speed(0.0):.3f} cells/step (deterministic: uniform, jam-free flow)")
print(f"  p = 0.25 -> mean speed {mean_speed(0.25):.3f} cells/step (lower: random dawdling perturbs the flow)")
