
program = [x for x in "roygbv"]
color_order = "roygbv"
dis = 0

while program:
    next = program.pop(0)
    n = 1
    while color_order[(dis + n) % len(color_order)] != next:
        n += 1
    dis += n

print(dis)

program = [x for x in "roygbv"]
program_color_count = {x: sum(1 for i in program if i == x) for x in set(program)}

dists = {}
for idx in range(len(color_order)):
    col_idx = color_order[idx]
    for i in set(program):
        n = 1
        col_i = color_order[(n + color_order.index(col_idx)) % len(color_order)]
        while i != col_i:
            n += 1
            col_i = color_order[(n + color_order.index(col_idx)) % len(color_order)]
        dists[(col_idx, col_i)] = n

current_color = color_order[0]
dis = 0
while any(program_color_count.values()):
    current_color_dists = {k: v for k, v in dists.items() if k[0] == current_color and k[1] in [kk for kk, vv in program_color_count.items() if vv > 0]}
    max_dist = max(current_color_dists, key=current_color_dists.get)
    dis += dists[max_dist]
    current_color = max_dist[1]
    program_color_count[max_dist[1]] -= 1

print(dis)
