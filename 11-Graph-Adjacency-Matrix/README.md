# Graph Representation: Adjacency Matrix

## Concept

A graph is a collection of **vertices** (nodes) connected by **edges**. Before you can run any graph algorithm (BFS, DFS, Dijkstra, etc.), you first need a way to *represent* the graph in code. An **Adjacency Matrix** is one of the two most common ways to do this (the other being an Adjacency List).

An adjacency matrix is simply a **2D grid** of size `V x V` (where `V` is the number of vertices). The cell at `matrix[u][v]` tells you whether there's an edge from vertex `u` to vertex `v`:
- `matrix[u][v] = 1` → there **is** an edge from `u` to `v`.
- `matrix[u][v] = 0` → there is **no** edge from `u` to `v`.

For a **directed** graph, only `matrix[u][v]` is set when there's an edge from `u` to `v` — the matrix is generally not symmetric. For an **undirected** graph, an edge goes both ways, so both `matrix[u][v]` and `matrix[v][u]` would be set to `1` (this example is written for a directed graph, with the undirected line commented out, ready to be enabled).

**Example:** for 4 vertices (`0, 1, 2, 3`) with a directed edge from `0 → 1`:

```
      0  1  2  3
   0 [0, 1, 0, 0]
   1 [0, 0, 0, 0]
   2 [0, 0, 0, 0]
   3 [0, 0, 0, 0]
```

**Complexity:**

| Operation | Time Complexity | Explanation |
|-----------|------------------|-------------|
| Check if edge `(u, v)` exists | O(1) | Direct array lookup: `matrix[u][v]` |
| Add an edge | O(1) | Direct array assignment |
| Iterate over all neighbors of a vertex | O(V) | Must scan an entire row, even if most entries are 0 |
| Build the matrix from `E` edges | O(V² + E) | O(V²) to allocate/zero the grid, plus O(E) to place the edges |

- **Space Complexity:** O(V²) — this is the matrix's biggest downside. Even a graph with very few edges still needs a full `V x V` grid, most of which is zeros. This makes adjacency matrices wasteful for **sparse graphs** (few edges relative to vertices), but efficient and simple for **dense graphs** (lots of edges) or when you need fast O(1) edge lookups.
- **Compare to Adjacency List:** an adjacency list only stores the neighbors that actually exist, using O(V + E) space — much better for sparse graphs, but checking whether a specific edge exists takes O(degree) instead of O(1).

## Code

```python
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
```

**Walkthrough of the code:**
- `create_adjacency_matrix(vertices, edges)` first builds a `vertices x vertices` grid filled entirely with `0`s using a nested list comprehension.
- It then loops through each `(u, v)` pair in `edges` and sets `matrix[u][v] = 1` to record that a directed edge exists from `u` to `v`.
- The commented-out `matrix[v][u] = 1` line is there so you can easily convert this into an **undirected** graph representation just by uncommenting it.
- In `main`, the program asks the user how many vertices and edges the graph has, reads each edge as a pair of vertex indices, builds the matrix, and prints it row by row.

### Run it
```bash
python adjacency_matrix.py
```
Example input for 4 vertices and 3 edges: `0 1`, `1 2`, `2 3`.
