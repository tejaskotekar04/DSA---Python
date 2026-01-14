# Selection Sort in Python

def selection_sort(arr):
    n = len(arr)
    
    # Traverse through all array elements
    for i in range(n - 1):
        # Find the minimum element in remaining unsorted array
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        
        # Swap the found minimum element with the first element
        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]

# ---------------- Example ----------------
arr = [64, 34, 25, 5, 22, 11, 90, 12]
print("Original array:", arr)

selection_sort(arr)
print("Sorted array:  ", arr)
