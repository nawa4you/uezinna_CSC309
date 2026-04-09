import heapq
from collections import deque

# --------- Graph Definition ---------
graph = {
    'A': {'B': 2, 'C': 5, 'D': 1},
    'B': {'A': 2, 'D': 2, 'E': 3},
    'C': {'A': 5, 'D': 2, 'F': 3},
    'D': {'A': 1, 'B': 2, 'C': 2, 'E': 1, 'F': 4},
    'E': {'B': 3, 'D': 1, 'G': 2},
    'F': {'C': 3, 'D': 4, 'G': 1},
    'G': {'E': 2, 'F': 1, 'H': 3},
    'H': {'G': 3}
}

heuristic = {
    'A': 7, 'B': 6, 'C': 6, 'D': 4,
    'E': 2, 'F': 2, 'G': 1, 'H': 0
}

start_node = 'A'
goal_node = 'H'

# ===================================
# Depth-First Search (DFS)
# ===================================
def dfs(graph, start, goal):
    visited = set()
    stack = [(start, [start])]
    nodes_expanded = 0

    while stack:
        node, path = stack.pop()
        
        if node in visited:
            continue
            
        visited.add(node)
        nodes_expanded += 1

        if node == goal:
            # Cost for DFS = the number of steps (edges)
            return path, len(path) - 1, nodes_expanded

        # Sorting reverse alphabetically so 'B' is popped before 'C' for deterministic behavior
        for neighbor in sorted(graph[node].keys(), reverse=True):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))
                
    return None, 0, nodes_expanded

# ===================================
# Breadth-First Search (BFS)
# ===================================
def bfs(graph, start, goal):
    visited = {start}
    queue = deque([(start, [start])])
    nodes_expanded = 0

    while queue:
        node, path = queue.popleft()
        nodes_expanded += 1

        if node == goal:
            return path, len(path) - 1, nodes_expanded

        for neighbor in sorted(graph[node].keys()):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
                
    return None, 0, nodes_expanded

# ===================================
# Uniform Cost Search (UCS)
# ===================================
def ucs(graph, start, goal):
    # Queue stores: (cumulative_cost, current_node, path_history)
    frontier = [(0, start, [start])]
    explored = set()
    nodes_expanded = 0

    while frontier:
        cost, node, path = heapq.heappop(frontier)

        if node in explored:
            continue
            
        explored.add(node)
        nodes_expanded += 1

        if node == goal:
            return path, cost, nodes_expanded

        for neighbor, weight in graph[node].items():
            if neighbor not in explored:
                heapq.heappush(frontier, (cost + weight, neighbor, path + [neighbor]))
                
    return None, 0, nodes_expanded

# ===================================
# A* Search
# ===================================
def a_star(graph, start, goal, heuristic):
    # Queue stores: (f_score, g_score, current_node, path_history)
    frontier = [(heuristic[start], 0, start, [start])]
    explored = set()
    nodes_expanded = 0

    while frontier:
        f_score, cost, node, path = heapq.heappop(frontier)

        if node in explored:
            continue
            
        explored.add(node)
        nodes_expanded += 1

        if node == goal:
            return path, cost, nodes_expanded

        for neighbor, weight in graph[node].items():
            if neighbor not in explored:
                g_score = cost + weight
                new_f_score = g_score + heuristic[neighbor]
                heapq.heappush(frontier, (new_f_score, g_score, neighbor, path + [neighbor]))
                
    return None, 0, nodes_expanded

# ===================================
# now to run and compare results
# ===================================
if __name__ == "__main__":
    print(f"{'Algorithm':<5} | {'Path Found':<40} | {'Cost/Steps':<12} | {'Nodes Expanded'}")
    print("-" * 65)
    
    path, cost, expanded = dfs(graph, start_node, goal_node)
    print(f"{'DFS':<5} | {str(path):<25} | {str(cost) + ' steps':<12} | {expanded}")
    
    path, cost, expanded = bfs(graph, start_node, goal_node)
    print(f"{'BFS':<5} | {str(path):<25} | {str(cost) + ' steps':<12} | {expanded}")
    
    path, cost, expanded = ucs(graph, start_node, goal_node)
    print(f"{'UCS':<5} | {str(path):<25} | {str(cost) + ' mins':<12} | {expanded}")
    
    path, cost, expanded = a_star(graph, start_node, goal_node, heuristic)
    print(f"{'A*':<5} | {str(path):<25} | {str(cost) + ' mins':<12} | {expanded}")