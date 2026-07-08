def dfs(graph, start_node):
    visited = set()

    def dfs_visit(node):
        visited.add(node)
        print(node, end=" ")

        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs_visit(neighbor)

    dfs_visit(start_node)


if __name__ == "__main__":
    graph = {
        'A': ['B'],
        'B': ['E'],
        'C': ['A', 'E'],
        'D': ['C'],
        'E': ['A', 'D'],
    }

    print("DFS Traversal starting from node D:")
    dfs(graph, 'D')
