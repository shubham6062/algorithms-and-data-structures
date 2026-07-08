# Insertion Sort

## Concept

Insertion Sort builds the final sorted array one element at a time. It works much like sorting a hand of playing cards: you pick up cards one by one, and for each new card, you slide it backward into its correct position among the cards you're already holding, which are always kept sorted.

**How it works, step by step:**
1. Assume the first element (index 0) is already "sorted" by itself.
2. Take the next element — call it the `key` — and compare it to the elements before it.
3. Shift every element that is **greater** than the `key` one position to the right, making room.
4. Insert the `key` into the gap that's left behind — this is now its correct sorted position among everything seen so far.
5. Repeat for every remaining element in the array, each time growing the sorted portion at the front by one.

**Complexity:**

| Case | Time Complexity | Explanation |
|------|-----------------|-------------|
| Best Case | O(n) | Array is already sorted — the inner `while` loop never shifts anything, just one comparison per element |
| Average Case | O(n²) | Roughly half the sorted portion needs shifting on average |
| Worst Case | O(n²) | Array is sorted in reverse order — every new element must shift all the way to the front |

- **Space Complexity:** O(1) — sorts in-place.
- **Stability:** Insertion Sort **is stable** — equal elements never get swapped past each other, since shifting only happens for strictly greater elements.

**When to use it:** Very efficient for small or nearly-sorted arrays, and it's an "online" algorithm — meaning it can sort a stream of data as it arrives, without needing the whole array up front. This is why many hybrid sorting algorithms (like Timsort, used in Python's built-in `sort()`) fall back to insertion sort for small sub-arrays.

## Code

```python
def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key


if __name__ == "__main__":
    arr = [12, 11, 13, 5, 6]
    insertion_sort(arr)

    print("Sorted array:", arr)
```

**Walkthrough of the code:**
- The outer loop (`for i in range(1, n)`) walks through the array starting from the second element, since a single element is trivially sorted.
- `key = arr[i]` grabs the "new card" being inserted, and `j = i - 1` starts scanning backward through the already-sorted portion.
- The `while` loop shifts elements right (`arr[j + 1] = arr[j]`) as long as they're bigger than `key`, opening up a gap.
- Once the loop stops (either `j < 0` or `arr[j] <= key`), `arr[j + 1] = key` drops the key into its correct spot.
- Running this on `[12, 11, 13, 5, 6]` produces `[5, 6, 11, 12, 13]`.

### Run it
```bash
python insertion_sort.py
```
