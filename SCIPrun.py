import time
from ortools.linear_solver import pywraplp

def read_input():
    with open('data.txt','r') as f:
        n = int(f.readline())
        cost = [list(map(int, f.readline().split())) for _ in range(n)]
        c = [list(map(int, f.readline().split())) for _ in range(n + 1)]
        return n, cost, c
def solve_model():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    x = {}
    for i in range(n + 1):
        for j in range(n + 1):
            if i != j:
                x[i, j] = solver.IntVar(0, 1, f'x_{i}_{j}')
    t = [solver.NumVar(0, solver.infinity(), f't_{i}') for i in range(n + 1)]
    solver.Add(t[0] == 0)
    for i in range(n + 1):
        solver.Add(sum(x[i, j] for j in range(n + 1) if i != j) == 1)
        solver.Add(sum(x[j, i] for j in range(n + 1) if i != j) == 1)
    M = 1e6 
    for i in range(1, n + 1):
        ei, li, di = cost[i - 1]
        solver.Add(t[i] >= ei)
        solver.Add(t[i] <= li)
        for j in range(1, n + 1):
            if i != j:
                solver.Add(t[j] >= t[i] + di + c[i][j] - M * (1 - x[i, j]))
    objective = solver.Objective()
    for i in range(n + 1):
        for j in range(n + 1):
            if i != j:
                objective.SetCoefficient(x[i, j], c[i][j])
    objective.SetMinimization()
    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        # Extract solution
        route = [0]
        current = 0
        visited = set([0])
        
        while len(route) < n + 1:
            for j in range(n + 1):
                if current != j and x[current, j].solution_value() > 0.5 and j not in visited:
                    route.append(j)
                    visited.add(j)
                    current = j
                    break
        if route[-1] == 0:
            route = route[:-1]
        
        return route[1:]
    else:
        return None
n,cost,c = read_input()
start_time = time.perf_counter()
solution = solve_model()
end_time = time.perf_counter()
runtime = end_time - start_time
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
