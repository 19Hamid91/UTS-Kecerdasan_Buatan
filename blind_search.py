from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

def bfs(graph, start, goal):
    """BFS"""
    print(f"\n--- Memulai BFS dari {start} ke {goal} ---")
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft() 
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
    return None

def dfs(graph, start, goal):
    """DFS"""
    print(f"\n--- Memulai DFS dari {start} ke {goal} ---")
    stack = [[start]]
    visited = set()

    while stack:
        path = stack.pop()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor in reversed(graph.get(node, [])):
                new_path = list(path)
                new_path.append(neighbor)
                stack.append(new_path)
    return None

start_node = 'A'
goal_node = 'F'

bfs_path = bfs(graph, start_node, goal_node)
print(f"Jalur BFS ditemukan: {bfs_path}")

dfs_path = dfs(graph, start_node, goal_node)
print(f"Jalur DFS ditemukan: {dfs_path}")