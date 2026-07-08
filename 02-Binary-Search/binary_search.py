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
