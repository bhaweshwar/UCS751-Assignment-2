"""UCS751 Assignment 2 - Question 1
(M, N) periodic review inventory simulation: M = 12, N = 4, 12 days.
Run:  python3 question1.py
"""
M, N, DAYS = 12, 4, 12
demand = [4, 2, 3, 2, 3, 4, 1, 2, 5, 3, 2, 1]
lead = {4: 1, 8: 2, 12: 0}                  # lead times on review days only
ORDER_COST, HOLD_COST, SHORT_COST = 120, 3, 25

inventory = M                                # Day 1 starts with 12 on hand
pending = []                                 # list of (arrival_day, quantity)
rows = []
for day in range(1, DAYS + 1):
    # Orders placed at end of day d with lead time L arrive at start of day d+L+1
    received = sum(q for (d, q) in pending if d == day)
    pending = [(d, q) for (d, q) in pending if d != day]
    begin = inventory + received
    d_today = demand[day - 1]
    end = max(begin - d_today, 0)            # unmet demand is lost
    short = max(d_today - begin, 0)
    order_q, order_l = None, None
    if day % N == 0:                         # review at the end of days 4, 8, 12
        position = end + sum(q for (_, q) in pending)    # on hand + on order
        order_q, order_l = M - position, lead[day]
        pending.append((day + order_l + 1, order_q))
    rows.append((day, received, begin, d_today, end, short, order_q, order_l))
    inventory = end

print("PART (a): 12-day simulation table")
print(f"{'Day':>3} {'Recvd':>6} {'Begin':>6} {'Demand':>7} {'End':>4} {'Short':>6} {'Order(Q,L)':>12}")
for (day, rec, beg, dem, end, sh, oq, ol) in rows:
    order = f"({oq}, {ol})" if oq is not None else "-"
    print(f"{day:>3} {rec:>6} {beg:>6} {dem:>7} {end:>4} {sh:>6} {order:>12}")

total_end = sum(r[4] for r in rows)
total_dem = sum(r[3] for r in rows)
total_short = sum(r[5] for r in rows)
orders = sum(1 for r in rows if r[6] is not None)
print("\nPART (b): Measures")
print(f"Sum of ending inventories = {total_end};  average ending inventory = {total_end}/{DAYS} = {total_end/DAYS:.4f} units/day")
print(f"Total demand = {total_dem}, lost sales = {total_short}, satisfied = {total_dem-total_short}")
print(f"Service level = {total_dem-total_short}/{total_dem} = {(total_dem-total_short)/total_dem:.4f}")
oc, hc, sc = orders * ORDER_COST, total_end * HOLD_COST, total_short * SHORT_COST
print(f"Ordering cost  = {orders} orders x Rs {ORDER_COST} = Rs {oc}")
print(f"Holding cost   = {total_end} unit-days x Rs {HOLD_COST} = Rs {hc}")
print(f"Shortage cost  = {total_short} units x Rs {SHORT_COST} = Rs {sc}")
print(f"TOTAL 12-day cost = Rs {oc + hc + sc}")
print(f"(If the order placed at the end of day 12 were excluded: Rs {oc - ORDER_COST + hc + sc})")
