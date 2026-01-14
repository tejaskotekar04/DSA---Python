# Insertion Sort in Python

def insertion_sort(arr):
    # Traverse from the 1st index to the end
    for i in range(1, len(arr)):
        key = arr[i]  # Current element to be placed
        j = i - 1     # Index of previous element

        # Move elements of arr[0..i-1], that are greater than key,
        # to one position ahead of their current position
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # Place the key at its correct position
        arr[j + 1] = key

# -------- Example --------
arr = [7, 12, 9, 11, 3]
insertion_sort(arr)
print(arr)  # Output: [3, 7, 9, 11, 12]
