# Heap (Priority Queue)

## Concept

A Heap is a special tree-shaped data structure that always keeps the "most important" element easily accessible at the root, in **O(1)** time. It's most commonly used to implement a **priority queue** — a queue where elements are served based on priority rather than insertion order.

There are two flavors:
- **Min-Heap:** the smallest element is always at the root. Popping always gives you the current minimum.
- **Max-Heap:** the largest element is always at the root. Popping always gives you the current maximum.

A heap is a **complete binary tree** (every level is fully filled except possibly the last, which fills left to right) that satisfies the **heap property**:
- In a min-heap, every parent node is **smaller than or equal to** its children.
- In a max-heap, every parent node is **greater than or equal to** its children.

Because it's a complete binary tree, a heap can be stored efficiently as a plain array — a node at index `i` has its children at indices `2i+1` and `2i+2`, with no pointers needed.

**Core operations:**
1. **Push (insert):** Add the new element at the next open spot (end of the array), then "bubble it up" — repeatedly swap it with its parent as long as it violates the heap property.
2. **Pop (extract):** Remove the root (the min or max), move the last element in the array to the root position, then "bubble it down" — repeatedly swap it with the smaller (min-heap) or larger (max-heap) child until the heap property is restored.
3. **Peek:** Just look at the root — no restructuring needed, since the root is already guaranteed to be the min/max.

Python's built-in `heapq` module only implements a **min-heap**. A common trick to simulate a **max-heap** — used in this example — is to store every value **negated**. The smallest negative number is the largest real number, so it naturally floats to the top; you just negate values again when reading them back out.

**Heap Sort:** Repeatedly popping from a heap until it's empty produces all the elements in sorted order — this is the basis of the Heap Sort algorithm, demonstrated at the bottom of the example.

**Complexity:**

| Operation | Time Complexity | Explanation |
|-----------|------------------|-------------|
| Peek (get min/max) | O(1) | It's always at index 0 |
| Push | O(log n) | May need to bubble up through the height of the tree, which is `log n` |
| Pop | O(log n) | May need to bubble down through the height of the tree |
| Build heap from `n` items | O(n) | Bulk `heapify` is more efficient than `n` individual pushes |
| Heap Sort (pop everything) | O(n log n) | `n` pops, each costing O(log n) |

- **Space Complexity:** O(n) to store `n` elements.

## Code

```python
from heapq import heappop, heappush, heapify


# Python's heapq only provides a MIN-heap.
# To simulate a MAX-heap, we store the negation of every value,
# so the smallest negative number (== the largest real number) stays on top.

heap = []
heapify(heap)  # Creating an empty heap

values = [10, 30, 20, 500, 250, 60, 210, 350]
for v in values:
    heappush(heap, -1 * v)

print("Head value of heap (max element): " + str(-1 * heap[0]))

element = heappop(heap)
print(f"Popped max element: {-1 * element}")

sorted_array = []
while heap:
    sorted_array.append(-1 * heappop(heap))
sorted_array.reverse()

print("Sorted Array in Ascending Order:", sorted_array)
```

**Walkthrough of the code:**
- `heapify(heap)` converts a list in-place into a valid heap structure (here it's just an empty list, so there's nothing to rearrange yet — but on a pre-filled list, this would reorganize it in O(n) time).
- Each `heappush(heap, -1 * v)` inserts the **negated** value. Because `heapq` is a min-heap, the smallest stored (negated) value automatically ends up at `heap[0]` — and since it's negated, that's the *largest* original value.
- `heap[0]` always lets you peek at the current max (after negating back) without removing it.
- `heappop(heap)` removes and returns the smallest element in the underlying heap (i.e., the largest original value), automatically re-balancing the heap afterward.
- The final loop repeatedly pops every **remaining** element (note: the earlier demo pop already removed the true maximum, `500`, from the heap), building up a descending list of the leftover values, which is then `reverse()`d to present them in ascending order — this final pop-everything loop is the core idea behind Heap Sort.

### Run it
```bash
python heap.py
```
