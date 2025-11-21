import heapq

def heuristic(a, b):
    # Simple heuristic based on alphabetical distance (works for A, B, C ...)
    return abs(ord(a) - ord(b))

def astar(graph, start, goal):
    # g_cost = cost from start to current node
    g_cost = {node: float('inf') for node in graph}
    g_cost[start] = 0

    # parent dictionary for path reconstruction
    parent = {node: None for node in graph}

    # Priority queue with f(n) = g(n) + h(n)
    pq = [(heuristic(start, goal), start)]

    visited = set()

    while pq:
        current_f, node = heapq.heappop(pq)

        if node in visited:
            continue
        visited.add(node)

        # Stop early when goal reached
        if node == goal:
            break

        for adj, weight in graph[node].items():
            tentative_g = g_cost[node] + weight

            # Relaxation
            if tentative_g < g_cost[adj]:
                g_cost[adj] = tentative_g
                parent[adj] = node
                f_cost = tentative_g + heuristic(adj, goal)
                heapq.heappush(pq, (f_cost, adj))

    # If goal not reachable
    if g_cost[goal] == float('inf'):
        return [], 0

    # Reconstruct path
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()

    return path, g_cost[goal]
