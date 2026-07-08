def dijkstra(graph, start, end):
    visited = set()  # Vertices whose shortest distance is finalized
    distance = {v: float('inf') for v in graph}  # Distance to every vertex starts at infinity
    previous = {v: None for v in graph}  # Stores the previous vertex in the shortest path

    distance[start] = 0  # Distance from start to itself is 0

    while len(visited) < len(graph):  # Loop until all vertices are visited

        # Select the unvisited vertex with the minimum distance
        current = None
        min_dist = float('inf')
        for v in graph:
            if v not in visited and distance[v] < min_dist:
                min_dist = distance[v]
                current = v

        visited.add(current)

        # Update distances of neighbours
        for neighbour, weight in graph[current]:
            if neighbour not in visited:
                new_dist = distance[current] + weight
                if new_dist < distance[neighbour]:
                    distance[neighbour] = new_dist
                    previous[neighbour] = current

    # Reconstruct the shortest path by walking backward from `end`
    path = []
    vertex = end
    while vertex is not None:
        path.append(vertex)
        vertex = previous[vertex]
    path.reverse()

    return path, distance[end]


if __name__ == "__main__":
    # Weighted graph: each vertex maps to a list of (neighbour, edge_weight) pairs
    graph = {
        'A': [('B', 2), ('C', 4)],
        'B': [('A', 2), ('C', 1), ('D', 7)],
        'C': [('A', 4), ('B', 1), ('D', 3)],
        'D': [('B', 7), ('C', 3)],
    }

    start = 'A'
    end = 'D'

    path, cost = dijkstra(graph, start, end)

    print("Shortest path:", " -> ".join(path))
    print("Total cost:", cost)
