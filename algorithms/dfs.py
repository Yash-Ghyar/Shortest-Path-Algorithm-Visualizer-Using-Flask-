def dfs(graph, start, goal, path=None, visited=None):
    if path is None:
        path = []
    if visited is None:
        visited = set()

    path = path + [start]

    if start == goal:
        return path, len(path) - 1

    visited.add(start)

    for node in graph.get(start, []):
        if node not in visited:
            new_path, cost = dfs(graph, node, goal, path, visited)
            if new_path:
                return new_path, cost

    return [], 0
