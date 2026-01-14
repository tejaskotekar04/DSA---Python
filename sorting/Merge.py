# Merge Sort in Python

def merge(arr, l, mid, r):
    # Create temporary arrays for left and right halves
    left = arr[l:mid+1]     # arr[l..mid]
    right = arr[mid+1:r+1]  # arr[mid+1..r]

    i = 0  # index for left array
    j = 0  # index for right array
    k = l  # index for merged array in arr

    # Merge the temp arrays back into arr[l..r]
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1

    # Copy any remaining elements from left[]
    while i < len(left):
        arr[k] = left[i]
        i += 1
        k += 1

    # Copy any remaining elements from right[]
    while j < len(right):
        arr[k] = right[j]
        j += 1
        k += 1

def merge_sort(arr, l, r):
    if l < r:
        mid = (l + r) // 2
        # Recursively sort first half
        merge_sort(arr, l, mid)
        # Recursively sort second half
        merge_sort(arr, mid + 1, r)
        # Merge the sorted halves
        merge(arr, l, mid, r)

# -------- Example --------
arr = [38, 27, 43, 3, 9, 82, 10]
print("Before sorting:", arr)

merge_sort(arr, 0, len(arr)-1)
print("After sorting:", arr)
