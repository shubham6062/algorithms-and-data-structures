# Linear Search

## Concept

Linear Search (also called Sequential Search) is the simplest searching algorithm. It checks every element in a list, one after another, from the beginning to the end, until it either finds the target value (the "key") or reaches the end of the list without finding it.

Think of it like looking for a name in an unsorted stack of papers — you flip through each page one at a time until you find the one you're looking for. There's no shortcut; you can't skip ahead because the papers aren't in any particular order.

**Key characteristics:**
- Works on both **sorted and unsorted** data — no ordering is required.
- Checks elements **one by one**, in sequence.
- Returns the **index** of the element if found, or a sentinel value (like `-1`) if not found.

**How it works, step by step:**
1. Start at the first element of the array.
2. Compare the current element with the target (`key`).
3. If it matches, return the current index — search is done.
4. If it doesn't match, move to the next element.
5. Repeat until the element is found or the array is exhausted.
6. If the end of the array is reached without a match, return `-1`.

**Complexity:**

| Case | Time Complexity | Explanation |
|------|-----------------|-------------|
| Best Case | O(1) | The target is the first element |
| Average Case | O(n) | Target is somewhere in the middle |
| Worst Case | O(n) | Target is the last element or not present at all |

- **Space Complexity:** O(1) — no extra memory is used besides the loop variable.

**When to use it:** Linear search is ideal for small datasets, or data that isn't sorted and doesn't need to be searched repeatedly (in which case sorting first and using Binary Search would be more efficient).

## Code

```python
def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1


if __name__ == "__main__":
    arr = [3, 7, 6, 10, 15, 23, 55, 13]
    key = 10

    index = linear_search(arr, key)

    if index != -1:
        print(f"Element {key} found at index {index}")
    else:
        print(f"Element {key} not found")
```

**Walkthrough of the code:**
- `linear_search(arr, key)` loops through every index `i` from `0` to `len(arr) - 1`.
- At each step it checks `arr[i] == key`. If true, it immediately returns that index (this is what gives the best case its O(1) speed — an early match short-circuits the loop).
- If the loop finishes without a match, the function returns `-1`, signaling "not found."
- In the example, `key = 10` is found at index `3` of the array `[3, 7, 6, 10, 15, 23, 55, 13]`.

### Run it
```bash
python linear_search.py
```
