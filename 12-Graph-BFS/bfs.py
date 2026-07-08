from collections import deque


def bfs(graph, start_node):
    # Keep track of all visited nodes
    visited = set()
    # Keep track of nodes to be explored (a queue)
    queue = deque([start_node])

    # Mark the start node as visited
    visited.add(start_node)

    # Continue the loop until the queue is empty
    while queue:
        # Dequeue a node from the front of the queue
        current_node = queue.popleft()
        print(current_node, end=" ")  # Process/visit the node

        # Iterate over all unvisited neighbors of the current node
        for neighbor in graph[current_node]:
            if neighbor not in visited:
                # Mark the neighbor as visited and enqueue it
                visited.add(neighbor)
                queue.append(neighbor)


if __name__ == "__main__":
    graph = {
        'A': ['B'],
        'B': ['E'],
        'C': ['A', 'E'],
        'D': ['C'],
        'E': ['A', 'D'],
    }

    print("BFS Traversal starting from node D:")
    bfs(graph, 'D')
