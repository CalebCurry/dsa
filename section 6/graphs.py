from collections import deque

graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D", "E"],
    "D": ["E"],
    "E": [],
}


## DFS
def dfs(graph, start):

    def _dfs(node):
        if node in seen:
            return
        seen.add(node)
        result.append(node)
        for neighbor in graph[node]:
            _dfs(neighbor)

    seen = set()
    result = []
    _dfs(start)
    return result


# BFS
def bfs(graph, start):
    seen = {start}
    queue = deque([start])
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)

    return result


print(dfs(graph, "A"))
print(bfs(graph, "A"))
