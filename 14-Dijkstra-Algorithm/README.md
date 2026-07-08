# Dijkstra's Algorithm

## Concept

Dijkstra's Algorithm finds the **shortest path** between a starting vertex and every other vertex in a **weighted** graph (where each edge has a "cost," like distance, time, or price), as long as all the weights are **non-negative**.

This is the classic algorithm behind things like GPS route planning — finding the cheapest/fastest way to get from point A to point D through a network of connected roads with different travel costs.

Unlike BFS (which finds the shortest path by number of edges, ignoring weights), Dijkstra's Algorithm accounts for the fact that a path with more edges might still be "cheaper" overall if those edges have small weights.

**How it works, step by step (this is a "greedy" algorithm):**
1. Set the distance to the `start` vertex to `0`, and every other vertex's distance to infinity (meaning "unknown/unreached so far").
2. Keep a set of `visited` vertices, whose shortest distance is now considered finalized. Start with this empty.
3. Repeat until every vertex has been visited:
   - Among all **unvisited** vertices, pick the one with the **smallest known distance** so far — call it `current`. (This greedy choice is what makes the algorithm correct: since all weights are non-negative, once you've found the shortest way to reach the closest remaining vertex, it can never be beaten by a longer route later.)
   - Mark `current` as visited.
   - Look at all of `current`'s neighbors. For each unvisited neighbor, calculate what the distance to it *would be* if you traveled through `current` (`distance[current] + edge_weight`). If that's shorter than the neighbor's currently known distance, update it — this step is called **relaxing** an edge — and remember that `current` is the predecessor on this better path.
4. Once every vertex is visited, `distance[end]` holds the shortest possible cost from `start` to `end`.
5. To reconstruct the actual path (not just its cost), walk backward from `end` using the `previous` dictionary (which stores each vertex's predecessor on its shortest path) until you reach `start`, then reverse that list.

**Complexity:**

| Operation | Time Complexity | Explanation |
|-----------|------------------|-------------|
| This simple/array-based implementation | O(V²) | For each of the `V` vertices, scanning all `V` vertices to find the minimum-distance unvisited one costs O(V), for O(V²) total |
| Optimized (using a min-heap/priority queue) | O((V + E) log V) | A binary heap lets you fetch the minimum-distance vertex in O(log V) instead of O(V) |

- **Space Complexity:** O(V) for the `distance`, `previous`, and `visited` structures.
- **Important limitation:** Dijkstra's Algorithm **does not work correctly with negative edge weights** — the greedy "finalize the closest vertex" assumption breaks down if a later, longer path could have a large negative weight that makes it cheaper overall. The **Bellman-Ford algorithm** handles negative weights (as long as there are no negative cycles).

## Code

```python
def dijkstra(graph, start, end):
    visited = set()
    distance = {v: float('inf') for v in graph}
    previous = {v: None for v in graph}

    distance[start] = 0

    while len(visited) < len(graph):

        # Select unvisited vertex with minimum distance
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

    # Reconstruct shortest path
    path = []
    vertex = end
    while vertex is not None:
        path.append(vertex)
        vertex = previous[vertex]
    path.reverse()

    return path, distance[end]
```

**Walkthrough of the code:**
- The `graph` is represented as a dictionary where each vertex maps to a list of `(neighbour, weight)` tuples — this is a **weighted adjacency list**.
- `distance` is initialized to infinity for every vertex except `start`, which begins at `0` — this represents "we don't know the shortest distance to anywhere yet, except ourselves."
- `previous` tracks, for each vertex, which vertex came right before it on the current best-known path — this is what lets the code rebuild the actual route at the end, not just its total cost.
- The main `while` loop repeatedly finds the closest unvisited vertex (`current`), locks it in as visited, then tries to **relax** every edge out of it — updating a neighbor's distance if going through `current` turns out to be cheaper than whatever was previously known.
- Once the loop finishes, the path-reconstruction step walks backward from `end` through the `previous` chain, then reverses the resulting list to read it from `start` to `end`.
- With the example graph, the shortest path from `'A'` to `'D'` is `A -> B -> C -> D` with a total cost of `6` (2 + 1 + 3), which beats the direct-ish alternative `A -> C -> D` (4 + 3 = 7).

### Run it
```bash
python dijkstra.py
```
