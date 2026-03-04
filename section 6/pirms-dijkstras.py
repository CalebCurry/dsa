import heapq

graph = {
    0: [(1, 4), (2, 3)],
    1: [(0, 4), (2, 1), (3, 2)],
    2: [(0, 3), (1, 1), (3, 4)],
    3: [(1, 2), (2, 4)],
}


def prim(graph, start=0):
    visited = set()
    min_heap = [(0, start)]
    total_cost = 0

    while min_heap:
        print(min_heap)
        weight, node = heapq.heappop(min_heap)

        if node in visited:
            continue

        print(weight, node)

        visited.add(node)
        total_cost += weight

        for neighbor, w in graph[node]:
            if neighbor not in visited:
                heapq.heappush(min_heap, (w, neighbor))

    return total_cost


def dijkstra(graph, start=0):
    dist = {node: float("inf") for node in graph}
    dist[start] = 0

    min_heap = [(0, start)]

    while min_heap:
        print(min_heap, dist)
        curr_dist, node = heapq.heappop(min_heap)

        if curr_dist > dist[node]:
            continue

        for neighbor, w in graph[node]:
            new_dist = curr_dist + w
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(min_heap, (new_dist, neighbor))

    return dist


print("Total cost:", prim(graph))
print("Dijkstras", dijkstra(graph))
