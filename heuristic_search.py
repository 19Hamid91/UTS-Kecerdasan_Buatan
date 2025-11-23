import heapq

graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'D': 1, 'E': 5},
    'C': {'F': 2},
    'D': {},
    'E': {'F': 1},
    'F': {}
}

heuristics = {
    'A': 4,
    'B': 2,
    'C': 2,
    'D': 4,
    'E': 1,
    'F': 0
}

def a_star(graph, heuristics, start, goal):
    print(f"\n--- Memulai A* Search dari {start} ke {goal} ---")
    
    queue = [(0 + heuristics[start], 0, start, [start])]
    visited = set()

    while queue:
        est_total, cost_so_far, current, path = heapq.heappop(queue)

        if current == goal:
            print(f"Total Cost: {cost_so_far}")
            return path

        if current in visited:
            continue
        visited.add(current)

        for neighbor, distance in graph.get(current, {}).items():
            if neighbor not in visited:
                new_cost = cost_so_far + distance
                new_est_total = new_cost + heuristics[neighbor]
                new_path = path + [neighbor]
                heapq.heappush(queue, (new_est_total, new_cost, neighbor, new_path))
    
    return None

start_node = 'A'
goal_node = 'F'
path = a_star(graph, heuristics, start_node, goal_node)
print(f"Jalur A* ditemukan: {path}")