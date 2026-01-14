# Recursive function to find sum of first n elements
def rec_sum(arr, n):
    # Base case: if n is 0, sum is 0
    if n <= 0:
        return 0
    # Recursive case: sum of first n-1 elements + last element
    return rec_sum(arr, n - 1) + arr[n - 1]

# Helper function to sum entire array
def array_sum(arr):
    return rec_sum(arr, len(arr))

# -------- Example --------
arr = [1, 2, 3, 4]
print(array_sum(arr))
