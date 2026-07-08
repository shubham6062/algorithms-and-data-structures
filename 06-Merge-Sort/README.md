# Merge Sort

## Concept

Merge Sort is a classic **divide-and-conquer** algorithm. Instead of sorting the whole array at once, it splits the array into smaller and smaller halves until each piece has just one element (which is trivially "sorted"), and then it merges those pieces back together in sorted order.

Think of it like sorting a huge pile of exam papers by splitting the pile between two people, having each of them split their half again between two more people, and so on, until each person has just one paper. Then, pairs of people merge their small sorted stacks together into bigger sorted stacks, all the way back up until there's one fully sorted pile.

**How it works, step by step:**
1. **Divide:** If the array has more than one element, split it into two halves.
2. **Conquer:** Recursively apply Merge Sort to each half, until each sub-array has 0 or 1 elements (already sorted by definition).
3. **Combine (Merge):** Take the two now-sorted halves and merge them into a single sorted array by repeatedly comparing the front elements of each half and taking the smaller one first.
4. Repeat this merging process going back up the recursion until the entire array is one sorted whole.

**Complexity:**

| Case | Time Complexity | Explanation |
|------|-----------------|-------------|
| Best Case | O(n log n) | The divide-and-merge process is the same regardless of the initial order |
| Average Case | O(n log n) | Splitting takes O(log n) levels, and merging at each level takes O(n) total |
| Worst Case | O(n log n) | Guaranteed, unlike Quick Sort, because the split is always balanced |

- **Space Complexity:** O(n) — unlike the in-place sorts above, merging requires extra arrays to hold the merged results.
- **Stability:** Merge Sort **is stable** — the merge step takes from the left half whenever there's a tie (`left[i] < right[j]` favors `left` on equality since it only moves to `right` when strictly less).

**Why it matters:** Merge Sort guarantees O(n log n) performance even in the worst case, which makes it much more predictable than algorithms like Quick Sort for large datasets. It's also well-suited to sorting linked lists and external/disk-based sorting, since it doesn't require random access the way array-index-based sorts do.

## Code

```python
def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left_half = arr[:mid]
    right_half = arr[mid:]

    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    return merge(sorted_left, sorted_right)


if __name__ == "__main__":
    unsorted_arr = [3, 7, 6, 10, 15, 23, 55, 13]
    sorted_arr = merge_sort(unsorted_arr)
    print("Sorted array:", sorted_arr)
```

**Walkthrough of the code:**
- `merge_sort(arr)` is the "divide" part. Its base case is `len(arr) <= 1` — a single element (or empty list) needs no sorting. Otherwise, it splits the array at the midpoint and **recursively** calls itself on each half.
- `merge(left, right)` is the "combine" part. It walks through both (already-sorted) halves at the same time using pointers `i` and `j`, always appending whichever front element is smaller to `result`.
- Once one half is exhausted, the `result.extend(...)` lines tack on whatever is left over from the other half (since it's already sorted, it can just be appended as-is).
- Running this on `[3, 7, 6, 10, 15, 23, 55, 13]` produces `[3, 6, 7, 10, 13, 15, 23, 55]`.

### Run it
```bash
python merge_sort.py
```
