# Binary Search

## Concept

Binary Search is an efficient algorithm for finding a target value in a **sorted** array. Instead of checking every element like Linear Search, it repeatedly cuts the search space in half.

Think of it like looking up a word in a physical dictionary. You don't start from page 1 — you open it roughly in the middle, see whether your word comes before or after that page, and then discard the half you don't need. You keep repeating this "check the middle, eliminate half" process until you land on the word.

**Key requirement:** the array **must already be sorted**. Binary search relies on being able to say "everything to the left is smaller, everything to the right is bigger" — which is only true if the data is ordered.

**How it works, step by step:**
1. Set two pointers: `low` at the start of the array, `high` at the end.
2. While `low <= high`:
   - Compute the middle index: `mid = (low + high) // 2`.
   - If `arr[mid]` equals the key, you've found it — return `mid`.
   - If `arr[mid]` is **less than** the key, the target must be in the right half, so move `low = mid + 1`.
   - If `arr[mid]` is **greater than** the key, the target must be in the left half, so move `high = mid - 1`.
3. If `low` ever exceeds `high`, the search space is empty and the key isn't in the array — return `-1`.

**Complexity:**

| Case | Time Complexity | Explanation |
|------|-----------------|-------------|
| Best Case | O(1) | Target is exactly at the middle on the first check |
| Average Case | O(log n) | Search space halves each iteration |
| Worst Case | O(log n) | Keeps halving until only one element remains |

- **Space Complexity:** O(1) for the iterative version shown here (a recursive version would use O(log n) stack space).

**Why it's fast:** Every comparison eliminates half of the remaining elements. For an array of 1,000,000 items, linear search might need up to a million checks, but binary search needs at most about 20 (since 2²⁰ ≈ 1,000,000).

## Code

```python
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1


if __name__ == "__main__":
    arr = [3, 6, 7, 10, 13, 15, 23, 55]
    key = 15

    index = binary_search(arr, key)

    if index != -1:
        print(f"Element {key} found at index {index}")
    else:
        print(f"Element {key} not found")
```

**Walkthrough of the code:**
- `low` and `high` define the current search window, initially the whole array.
- `mid` is recalculated every loop iteration as the midpoint of the current window.
- Depending on how `arr[mid]` compares to `key`, either `low` or `high` is moved inward, shrinking the window.
- The loop ends either by finding the key (`return mid`) or by the window collapsing (`low > high`), meaning the key isn't present.
- In the example, searching for `15` in `[3, 6, 7, 10, 13, 15, 23, 55]` finds it at index `5`.

### Run it
```bash
python binary_search.py
```
