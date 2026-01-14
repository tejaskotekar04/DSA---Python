# Quick Sort in Python

def partition(arr, low, high):
    pivot = arr[high]  # Choose the last element as pivot
    i = low - 1        # Index of smaller element

    # Traverse through all elements
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            # Swap arr[i] and arr[j]
            arr[i], arr[j] = arr[j], arr[i]

    # Place pivot at correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr, low, high):
    if low < high:
        # Partitioning index
        pi = partition(arr, low, high)

        # Recursively sort elements before partition
        quick_sort(arr, low, pi - 1)
        # Recursively sort elements after partition
        quick_sort(arr, pi + 1, high)

# ---------------- Example ----------------
arr = [11, 9, 12, 7, 3]
print("Before sorting:", arr)

quick_sort(arr, 0, len(arr) - 1)
print("After sorting:", arr)
