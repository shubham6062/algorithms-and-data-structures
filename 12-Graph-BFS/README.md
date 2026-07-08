# Breadth-First Search (BFS)

## Concept

Breadth-First Search is a graph traversal algorithm that explores a graph **level by level**, outward from a starting node. It visits **all** of the start node's direct neighbors first, before moving on to their neighbors, and so on — like ripples spreading outward from a stone dropped in water.

This "explore the nearest nodes first" behavior is why BFS is the go-to algorithm for finding the **shortest path** between two nodes in an **unweighted** graph — the first time BFS reaches a target node is guaranteed to be via the shortest possible number of edges.

**How it works, step by step:**
1. Start at the given `start_node`. Mark it as visited and add it to a **queue** (a first-in-first-out structure).
2. While the queue isn't empty:
   - Remove (dequeue) the node at the front of the queue — call it the `current_node`.
   - Process/visit it (in this example, just print it).
   - Look at all of `current_node`'s neighbors. For each neighbor that hasn't been visited yet, mark it visited and add it to the back of the queue.
3. Repeat until the queue is completely empty — at that point every node reachable from the start has been visited.

The **queue** is the key ingredient — because it's FIFO, nodes are always processed in the order they were discovered, which naturally produces the level-by-level spreading pattern. (Depth-First Search, by contrast, uses a stack instead of a queue and dives deep down one path before backtracking.)

The **visited set** is equally important: without it, the algorithm could revisit the same node forever in a graph containing cycles.

**Complexity:**

| Operation | Time Complexity | Explanation |
|-----------|------------------|-------------|
| Full traversal | O(V + E) | Every vertex is enqueued/dequeued once (O(V)), and every edge is examined once when checking neighbors (O(E)) |

- **Space Complexity:** O(V) — for the `visited` set and the `queue`, which in the worst case could hold every vertex.

## Code

```python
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
```

**Walkthrough of the code:**
- The `graph` is represented as a dictionary (an **adjacency list**), where each key is a node and its value is a list of that node's outgoing neighbors.
- `deque` from Python's `collections` module is used as the queue, since it supports efficient O(1) additions/removals from both ends (a plain list's `pop(0)` would be O(n)).
- `visited` prevents the algorithm from processing the same node twice, which matters especially in graphs with cycles.
- Each iteration of the `while` loop pops the oldest-added node (`popleft()`), visits it, then pushes any brand-new neighbors onto the back of the queue (`append()`), keeping the FIFO order intact.
- Starting from `'D'` in this graph, the traversal visits `D`, then `D`'s neighbor `C`, then `C`'s unvisited neighbors `A` and `E`, then their remaining unvisited neighbors — producing the order `D C A E B` (based on this graph's directed edges).

### Run it
```bash
python bfs.py
```
