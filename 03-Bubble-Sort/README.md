# Bubble Sort

## Concept

Bubble Sort is one of the simplest sorting algorithms. It repeatedly steps through the array, compares each pair of **adjacent** elements, and swaps them if they're in the wrong order. After each full pass through the array, the largest unsorted element "bubbles up" to its correct position at the end — much like a bubble rising to the top of water.

**How it works, step by step:**
1. Go through the array from left to right, comparing each element to the one next to it.
2. If the left element is bigger than the right one, swap them.
3. By the end of one full pass, the largest element is guaranteed to be at the last position.
4. Repeat the pass, but ignore the last element (it's already sorted), so each pass gets shorter.
5. Keep repeating until a full pass happens with **no swaps** — that means the array is already sorted, so the algorithm can stop early.

**Complexity:**

| Case | Time Complexity | Explanation |
|------|-----------------|-------------|
| Best Case | O(n) | Array is already sorted; one pass with no swaps confirms it and the loop exits early |
| Average Case | O(n²) | Random order requires many comparisons and swaps |
| Worst Case | O(n²) | Array is sorted in reverse order — maximum swaps needed |

- **Space Complexity:** O(1) — sorting happens in-place, no extra array is used.
- **Stability:** Bubble Sort is a **stable** sort — equal elements keep their original relative order.

**When to use it:** Rarely used in practice for large datasets because O(n²) is slow, but it's a great teaching tool for understanding comparison-based sorting, and it performs well on nearly-sorted data thanks to the early-exit optimization.

## Code

```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break


if __name__ == "__main__":
    arr = [33, 34, 25, 12, 22, 11, 90]
    bubble_sort(arr)
    print(arr)
```

**Walkthrough of the code:**
- The **outer loop** (`for i in range(n)`) controls how many passes are made over the array.
- The **inner loop** (`for j in range(0, n - i - 1)`) compares each pair of adjacent elements, `arr[j]` and `arr[j+1]`. The `- i` shrinks the range each pass, since the last `i` elements are already sorted and don't need to be checked again.
- `arr[j], arr[j + 1] = arr[j + 1], arr[j]` is Python's way of swapping two values without a temporary variable.
- `swapped` tracks whether any swap happened during a pass. If a full pass completes with no swaps, the array must already be sorted, so the function `break`s out early instead of doing unnecessary extra passes.
- Running this on `[33, 34, 25, 12, 22, 11, 90]` produces `[11, 12, 22, 25, 33, 34, 90]`.

### Run it
```bash
python bubble_sort.py
```
