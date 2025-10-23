import numpy as np
import random
def calculate_total_travel_time(tour, travel_time):
    total_travel = 0
    for i in range(len(tour) - 1):
        total_travel += travel_time[tour[i]][tour[i + 1]]
    return total_travel
def calculate_total_time(tour, travel_time, delivery_times, time_windows):
    current_time = 0
    for i in range(len(tour) - 1):
        current_time += travel_time[tour[i]][tour[i + 1]]
        if tour[i + 1] != 0:
            # Kiểm tra time window
            if current_time > time_windows[tour[i + 1] - 1][1]:
                return float('inf')
            if current_time < time_windows[tour[i + 1] - 1][0]:
                current_time = time_windows[tour[i + 1] - 1][0]
            current_time += delivery_times[tour[i + 1] - 1]
    return current_time

# Tham số ACO đã điều chỉnh cho bài toán lớn
alpha = 1       # ảnh hưởng pheromone
beta = 5        # ảnh hưởng heuristic
rho = 0.05      # tỉ lệ bay hơi pheromone
Q = 100         # hằng số dùng để cập nhật pheromone
iterations = 300
n_ants = 30

def ant_colony_optimization(N, time_windows, delivery_times, travel_time):
    pheromone = np.ones((N + 1, N + 1))
    best_solution = None
    best_time = float('inf')
    
    heuristic = np.zeros((N + 1, N + 1))
    for i in range(N + 1):
        for j in range(1, N + 1):
            if i != j:
                travel_cost = travel_time[i][j]
                window_size = time_windows[j - 1][1] - time_windows[j - 1][0]
                # heuristic chỉ ưu tiên travel_cost, tránh chia cho 0 nếu window_size rất nhỏ
                heuristic[i][j] = 1.0 / (travel_cost + 1)
    
    def greedy_solution():
        solution = [0]
        visited = set([0])
        current_time = 0
        
        while len(visited) < N + 1:
            best_candidate = None
            best_finish_time = float('inf')
            
            for candidate in range(1, N + 1):
                if candidate in visited:
                    continue
                    
                arrival_time = current_time + travel_time[solution[-1]][candidate]
                if arrival_time <= time_windows[candidate - 1][1]:
                    service_start = max(arrival_time, time_windows[candidate - 1][0])
                    finish_time = service_start + delivery_times[candidate - 1]
                    if finish_time < best_finish_time:
                        best_candidate = candidate
                        best_finish_time = finish_time
            
            if best_candidate is None:
                break
                
            solution.append(best_candidate)
            visited.add(best_candidate)
            current_time = best_finish_time
        
        if len(solution) == N + 1:
            solution.append(0)
            return solution
        return None

    # Khởi tạo pheromone dựa trên lời giải greedy nếu có
    greedy_sol = greedy_solution()
    if greedy_sol:
        greedy_time = calculate_total_time(greedy_sol, travel_time, delivery_times, time_windows)
        if greedy_time != float('inf'):
            best_solution = greedy_sol
            best_time = greedy_time
            # tăng pheromone cho lời giải greedy
            for i in range(len(greedy_sol) - 1):
                pheromone[greedy_sol[i]][greedy_sol[i+1]] += Q / greedy_time

    prob_matrix = np.zeros((N + 1, N + 1))
    
    for iteration in range(iterations):
        all_solutions = []
        
        for i in range(N + 1):
            for j in range(N + 1):
                if i != j and j != 0:
                    prob_matrix[i][j] = (pheromone[i][j] ** alpha) * (heuristic[i][j] ** beta)
        
        for ant in range(n_ants):
            solution = [0]
            visited = [False] * (N + 1)
            visited[0] = True
            current_time = 0
            
            for step in range(N):
                current = solution[-1]
                candidates = []
                probs = []
                
                for next_city in range(1, N + 1):
                    if not visited[next_city]:
                        arrival_time = current_time + travel_time[current][next_city]
                        if arrival_time <= time_windows[next_city - 1][1]:
                            candidates.append(next_city)
                            probs.append(prob_matrix[current][next_city])
                
                if not candidates:
                    break
                
                if len(candidates) == 1:
                    next_city = candidates[0]
                else:
                    total_prob = sum(probs)
                    if total_prob == 0:
                        next_city = random.choice(candidates)
                    else:
                        probs = [p / total_prob for p in probs]
                        next_city = random.choices(candidates, probs)[0]
                
                solution.append(next_city)
                visited[next_city] = True
                
                arrival_time = current_time + travel_time[current][next_city]
                service_start = max(arrival_time, time_windows[next_city - 1][0])
                current_time = service_start + delivery_times[next_city - 1]

            if len(solution) == N + 1:
                solution.append(0)
                total_time = calculate_total_time(solution, travel_time, delivery_times, time_windows)
                if total_time != float('inf'):
                    all_solutions.append((solution, total_time))
                    if total_time < best_time:
                        best_solution = solution
                        best_time = total_time

        # Bay hơi pheromone
        pheromone *= (1 - rho)
        
        # Cập nhật pheromone từ tất cả solutions tốt (top 3 ví dụ)
        if all_solutions:
            all_solutions.sort(key=lambda x: x[1])
            top_k = min(3, len(all_solutions))
            for sol, total_time in all_solutions[:top_k]:
                deposit = Q / total_time
                for i in range(len(sol) - 1):
                    pheromone[sol[i]][sol[i + 1]] += deposit

        # Optional: in tiến độ
        if iteration % 50 == 0 or iteration == iterations - 1:
            print(f"Iteration {iteration+1}/{iterations}, Best time: {best_time}")

    return best_solution, best_time

def in_data():
    with open('data.txt','r') as f:
        n = int(f.readline())
        cost = [list(map(int, f.readline().split())) for _ in range(n)]
        c = [list(map(int, f.readline().split())) for _ in range(n + 1)]
        return n, cost, c

n, cost, c = in_data()

time_windows = []
delivery_times = []

for ei, li, d in cost:
    time_windows.append((ei, li))
    delivery_times.append(d)
travel_time = c
best_solution, best_time = ant_colony_optimization(n, time_windows, delivery_times, travel_time)

best_solution, best_time = ant_colony_optimization(n, time_windows, delivery_times, travel_time)

if best_solution is not None:
    print(n)
    customer_sequence = [city for city in best_solution if city != 0]
    print(' '.join(map(str, customer_sequence)))
    total_travel = calculate_total_travel_time(best_solution, travel_time)
    print("Tổng thời gian di chuyển giữa các điểm:", total_travel)
else:
    print("No valid solution found.")
