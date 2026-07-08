def create_adjacency_matrix(vertices, edges):
    # Initialize a matrix with zeros
    matrix = [[0 for _ in range(vertices)] for _ in range(vertices)]

    # Add edges
    for u, v in edges:
        matrix[u][v] = 1
        # matrix[v][u] = 1   # Uncomment this line if the graph is undirected

    return matrix


if __name__ == "__main__":
    vertices = int(input("Enter number of vertices: "))
    edges_count = int(input("Enter number of edges: "))

    edges = []
    print("Enter edges (u v):")
    for _ in range(edges_count):
        u, v = map(int, input().split())
        edges.append((u, v))

    adj_matrix = create_adjacency_matrix(vertices, edges)

    print("\nAdjacency Matrix:")
    for row in adj_matrix:
        print(row)
