from heapq import heappop, heappush, heapify


if __name__ == "__main__":
    # Python's heapq only provides a MIN-heap.
    # To simulate a MAX-heap, we store the negation of every value,
    # so the smallest negative number (== the largest real number) stays on top.

    heap = []
    heapify(heap)  # Creating an empty heap

    values = [10, 30, 20, 500, 250, 60, 210, 350]
    for v in values:
        heappush(heap, -1 * v)

    print("Head value of heap (max element): " + str(-1 * heap[0]))

    print("The heap elements (internal array order): ")
    for i in heap:
        print((-1 * i), end=" ")
    print("\n")

    element = heappop(heap)
    print(f"Popped max element: {-1 * element}")
    print("Remaining heap elements: ")
    for i in heap:
        print(-1 * i, end=' ')
    print()

    sorted_array = []
    while heap:
        sorted_array.append(-1 * heappop(heap))

    sorted_array.reverse()

    print("\nSorted Array in Ascending Order:")
    for i in sorted_array:
        print(i, end=" ")
