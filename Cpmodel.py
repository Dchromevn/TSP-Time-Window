import sys
import time
from ortools.sat.python import cp_model
def read_input(filename):
    with open(filename, 'r') as f:
        n = int(f.readline())
        cost = [list(map(int, f.readline().split())) for _ in range(n)]
        c = [list(map(int, f.readline().split())) for _ in range(n + 1)]
    return n, cost, c

def solve_model(n, cost, c):
    model = cp_model.CpModel()
    x = {}
    for i in range(n + 1):
        for j in range(n + 1):
            if i != j:
                x[i, j] = model.NewBoolVar(f'x_{i}_{j}')
    MAX_TIME = 10**6
    t = [model.NewIntVar(0, MAX_TIME, f't_{i}') for i in range(n + 1)]

    for i in range(n + 1):
        model.Add(sum(x[i, j] for j in range(n + 1) if i != j) == 1)
        model.Add(sum(x[j, i] for j in range(n + 1) if i != j) == 1)

    for i in range(1, n + 1):
        ei, li, _ = cost[i - 1]
        model.Add(t[i] >= ei)
        model.Add(t[i] <= li)

    for i in range(n + 1):
        for j in range(n + 1):
            if i != j and j != 0:
                di = cost[i - 1][2] if i >= 1 else 0
                model.Add(t[j] >= t[i] + di + c[i][j]).OnlyEnforceIf(x[i, j])

    total_cost = sum(c[i][j] * x[i, j] for i in range(n + 1) for j in range(n + 1) if i != j)
    model.Minimize(total_cost)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        route = [0]
        current = 0
        visited = set([0])
        while len(route) < n + 1:
            found = False
            for j in range(n + 1):
                if current != j and (current, j) in x and solver.BooleanValue(x[current, j]) and j not in visited:
                    route.append(j)
                    visited.add(j)
                    current = j
                    found = True
                    break
            if not found:
                break
        if route[-1] == 0:
            route = route[:-1]
        return route[1:]
    else:
        return None
n,cost,c = read_input()
start = time.perf_counter()
solution = solve_model()
end = time.perf_counter()
runtime = end - start

if solution:
    sum=c[0][solution[0]]
    for i in range(len(solution)-1):
        sum+=c[solution[i]][solution[i+1]]

    print(n)
    print(' '.join(map(str, solution)))
    print(sum)
else:
    print("No solution found")

print(f"Runtime: {runtime:.4f} seconds")
