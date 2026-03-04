from collections import deque

graph = {
    "A": ["B", "C", "D"],
    "B": ["E", "F", "G"],
    "C": ["E", "F", "G"],
    "D": ["E", "F", "G"],
    "E": ["H", "I"],
    "F": ["H", "I"],
    "G": ["H", "I"],
    "H": ["J"],
    "I": ["J"],
    "J": [],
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


## topological sort
# main changes from DFS:
# we will use a postorder traversal
# we will iterate through all of the nodes instead of just a single starting point
# we will reverse the end result
def topological_sort(graph):

    def _dfs(node):
        if node in seen:
            return
        seen.add(node)
        for neighbor in graph[node]:
            _dfs(neighbor)
        result.append(node)

    seen = set()
    result = []

    for node in graph:
        _dfs(node)

    return result[::-1]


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


def count_paths_backtrack(graph, node, destination):
    if node == destination:
        return 1

    count = 0
    for neighbor in graph[node]:
        count += count_paths_backtrack(graph, neighbor, destination)
    return count


def count_paths_dp(graph, start, destination):
    memo = {}

    def _count(node):
        if node == destination:
            return 1

        if node in memo:
            return memo[node]

        count = 0
        for neighbor in graph[node]:
            count += _count(neighbor)

        memo[node] = count
        return count

    return _count(start)


def count_paths_dp_bottom_up(graph, start, destination):
    topo = topological_sort(graph)[::-1]

    dp = {node: 0 for node in graph}
    dp[destination] = 1

    for node in topo:
        # value of any node is the sum of its neighbors
        for neighbor in graph[node]:
            dp[node] += dp[neighbor]

    return dp[start]


print(count_paths_backtrack(graph, "A", "J"))
print(count_paths_dp(graph, "A", "J"))
print(count_paths_dp_bottom_up(graph, "A", "J"))
