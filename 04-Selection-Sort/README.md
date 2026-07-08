# Selection Sort

## Concept

Selection Sort divides the array into two parts: a **sorted** part at the front (initially empty) and an **unsorted** part at the back (initially the whole array). On every pass, it scans the unsorted part to find the **smallest** element, and swaps it into the next position of the sorted part.

Imagine sorting a hand of playing cards by repeatedly picking out the smallest card from the remaining pile and placing it at the end of a new, ordered pile — that's exactly what Selection Sort does.

**How it works, step by step:**
1. Start with `i = 0`, treating everything from index `0` onward as "unsorted."
2. Scan the unsorted portion (`j` from `i+1` to the end) to find the index of the smallest element — track it as `min_index`.
3. Once the scan finishes, swap `arr[i]` with `arr[min_index]`. Now the smallest remaining element is in its correct sorted position.
4. Move `i` forward by one, shrinking the unsorted portion, and repeat.
5. Continue until `i` reaches the end of the array — at that point everything is sorted.

**Complexity:**

| Case | Time Complexity | Explanation |
|------|-----------------|-------------|
| Best Case | O(n²) | Still has to scan the whole unsorted portion every time to find the minimum, even if the array is already sorted |
| Average Case | O(n²) | Same reasoning — no shortcuts exist |
| Worst Case | O(n²) | Same number of comparisons regardless of input order |

- **Space Complexity:** O(1) — sorts in-place.
- **Stability:** Selection Sort is generally **not stable** (equal elements can be reordered) in this swap-based form.
- **Notable trait:** Unlike Bubble Sort, Selection Sort's number of comparisons never changes based on input order — but it does minimize the number of **swaps** (at most `n - 1` swaps total), which can matter when swapping is expensive (e.g., large records).

## Code

```python
def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]


if __name__ == "__main__":
    arr = [12, 11, 13, 5, 6]
    selection_sort(arr)

    print("Sorted array:", arr)
```

**Walkthrough of the code:**
- The **outer loop** (`for i in range(n)`) marks the boundary between the sorted prefix and unsorted suffix of the array.
- `min_index` starts as `i` — the assumption is that the current position already holds the minimum, until proven otherwise.
- The **inner loop** (`for j in range(i + 1, n)`) checks every remaining unsorted element; whenever a smaller value is found, `min_index` is updated to point to it.
- After the inner loop finishes, `arr[i], arr[min_index] = arr[min_index], arr[i]` places the true minimum of the unsorted region at position `i`.
- Running this on `[12, 11, 13, 5, 6]` produces `[5, 6, 11, 12, 13]`.

### Run it
```bash
python selection_sort.py
```
