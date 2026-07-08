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
