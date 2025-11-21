import heapq

def dijkstra(graph, start, goal):
    # Distance dictionary: stores the shortest known distance to each node
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    
    # Parent dictionary to reconstruct the path
    parent = {node: None for node in graph}

    # Priority queue: (distance, node)
    pq = [(0, start)]
    
    visited = set()

    while pq:
        current_cost, node = heapq.heappop(pq)

        if node in visited:
            continue
        visited.add(node)

        # Stop early if goal reached
        if node == goal:
            break

        # Explore neighbors
        for adj, weight in graph[node].items():
            new_cost = current_cost + weight

            # Relaxation step
            if new_cost < dist[adj]:
                dist[adj] = new_cost
                parent[adj] = node
                heapq.heappush(pq, (new_cost, adj))

    # If goal unreachable
    if dist[goal] == float('inf'):
        return [], 0

    # Reconstruct path using parent map
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()

    return path, dist[goal]
