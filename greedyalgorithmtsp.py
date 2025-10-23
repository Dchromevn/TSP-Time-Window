import time
def in_data():
    with open('data.txt','r') as f:
        n=int(f.readline())
        cost=[list(map(int,f.readline().split())) for _ in range (n)]
        c=[list(map(int,f.readline().split())) for _ in range(n+1)]
        return n,cost,c
def check_route(route,cost,c):
    time=0
    stay=0
    for cid in route:
        e,l,d=cost[cid-1]
        travel_time=c[stay][cid]
        arrival=time+travel_time
        if arrival>l:
            return False
        time=max(arrival,e)+d
        stay=cid
    return True
def total_time(route,c):
    time=0
    stay=0
    for cid in route:
        time+=c[stay][cid]
        stay=cid
   
    return time
def greedy_firstsolu(n,cost,c):
    unvisited=set(range(1,n+1))
    route=[]
    time=0
    stay=0
    while unvisited:
        possitive_city=[]
        for cid in unvisited:
            e,l,d=cost[cid-1]
            travel_time=c[stay][cid]
            arrival=time+travel_time
            if arrival<=l:
                wait_time=max(e-arrival,0)
                finish_time=arrival+wait_time+d
                possitive_city.append((finish_time,travel_time,cid))
        if not possitive_city:
            return []
        possitive_city.sort()
        finishtime, _, choice = possitive_city[0]
        time=finishtime
        stay=choice
        route.append(stay)
        unvisited.remove(stay)
    return route
def local_search(route, cost, c):
    best_route=route
    best_cost=total_time(best_route, c)
    improved=True
    while improved:
        improved = False
        for i in range(len(route) - 1):
            for j in range(i + 1, len(route)):
                new_route = best_route[:]
                new_route[i], new_route[j] = new_route[j], new_route[i]
                if check_route(new_route, cost, c):
                    new_cost = total_time(new_route, c)
                    if new_cost < best_cost:
                        best_cost = new_cost
                        best_route = new_route
                        improved = True
        route = best_route
    return best_route
def sol():
    start_time = time.perf_counter()
    n, cost, c = in_data()
    initial = greedy_firstsolu(n, cost, c)
    if not check_route(initial, cost, c):
        print("Infeasible")
        return None   
    optimized = local_search(initial, cost, c)
    print("Optimized route:", " ".join(map(str, optimized)))
    print("Total travel cost after optimization:", total_time(optimized, c))
    end_time = time.perf_counter()
    print(f"Local Search time: {end_time - start_time:.4f} seconds")

sol()
            