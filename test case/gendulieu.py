from random import randint, shuffle, seed
seed(18)

def gen_feasible_test(n):
    d = [randint(1, 20) for _ in range(n)]
    route = list(range(1, n + 1))
    shuffle(route)

    c = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(i + 1, n + 1):
            if i == 0:
                c[i][j] = c[j][i] = randint(1, 200)
            else:
                c[i][j] = c[j][i] = randint(1, 300)

    cost = [None] * (n + 1)
    time = 0
    stay = 0
    for idx in route:
        travel = c[stay][idx]
        arrival = time + travel
        jitter = randint(-30, 30)  # thêm nhiễu vào ei
        ei = max(0, arrival + jitter)
        li = ei + 500
        cost[idx] = (ei, li, d[idx - 1])
        time = max(arrival, ei) + d[idx - 1]
        stay = idx

    with open("data.txt", "w") as f:
        f.write(f"{n}\n")
        for i in range(1, n + 1):
            e, l, dval = cost[i]
            f.write(f"{e} {l} {dval}\n")
        for row in c:
            f.write(" ".join(map(str, row)) + "\n")
gen_feasible_test(200)