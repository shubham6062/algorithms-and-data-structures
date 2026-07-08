# Depth-First Search (DFS)

## Concept

Depth-First Search is a graph traversal algorithm that explores as **far as possible** down one path before backtracking. Rather than fanning out level-by-level like BFS, DFS commits to a neighbor, then commits to *that* neighbor's neighbor, and keeps diving deeper until it hits a dead end — a node with no unvisited neighbors — at which point it backtracks to the most recent branching point and tries a different path.

Think of it like exploring a maze by always taking the first available turn and following that corridor to its very end before backtracking to try the next turn you skipped.

**How it works, step by step:**
1. Start at the given `start_node`. Mark it visited and process it (in this example, print it).
2. Look at its neighbors one at a time. For the first unvisited neighbor, **recursively** repeat this whole process on that neighbor — fully exploring everything reachable through it — before returning to check the next neighbor.
3. When a node has no unvisited neighbors left, the recursion naturally "returns" (backtracks) to whichever call is one level up, which then continues checking *its* remaining neighbors.
4. This continues until every node reachable from the start has been visited.

DFS is naturally expressed with **recursion** (as in this example) because the "dive in, then come back" behavior is exactly what a call stack does. It can also be implemented iteratively using an explicit **stack** (LIFO) instead of recursion — conceptually, BFS uses a queue and DFS uses a stack.

**Common uses:** detecting cycles in a graph, topological sorting, finding connected components, solving maze/puzzle-style problems, and pathfinding where any valid path (not necessarily the shortest) is acceptable.

**Complexity:**

| Operation | Time Complexity | Explanation |
|-----------|------------------|-------------|
| Full traversal | O(V + E) | Every vertex is visited once (O(V)), and every edge is examined once when checking neighbors (O(E)) |

- **Space Complexity:** O(V) — for the `visited` set, plus O(h) for the recursive call stack, where `h` can be as large as O(V) in the worst case (e.g., a long chain-like graph).

## Code

```python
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
```

**Walkthrough of the code:**
- The `graph` is represented as an adjacency-list dictionary, same as in the BFS example.
- `dfs(graph, start_node)` sets up a shared `visited` set and defines an inner helper function, `dfs_visit`, which does the actual recursive traversal (keeping it nested means it can freely access `visited` and `graph` without needing to pass them as extra parameters every call).
- `dfs_visit(node)` marks the current node visited and prints it, then loops through its neighbors. For each neighbor not yet visited, it calls `dfs_visit(neighbor)` — this recursive call is what causes the algorithm to plunge deeper into the graph before trying the current node's other neighbors.
- Once a recursive call returns (because it hit a dead end), the `for` loop in the *calling* frame resumes, checking whatever neighbors are left.
- Starting from `'D'` in this graph, DFS visits `D`, dives into its only neighbor `C`, then `C`'s neighbor `A`, then `A`'s neighbor `B`, then `B`'s neighbor `E` — producing the order `D C A B E`.

### Run it
```bash
python dfs.py
```
