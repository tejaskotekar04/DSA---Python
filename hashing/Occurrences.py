def max_distance(arr):
    # Dictionary to store the first index of each element
    first_index = {}
    max_dist = 0

    for i, num in enumerate(arr):
        # If this is the first occurrence of num, store its index
        if num not in first_index:
            first_index[num] = i
        else:
            # Update maximum distance
            max_dist = max(max_dist, i - first_index[num])

    return max_dist

# Example usage
arr = [1, 1, 2, 2, 2, 1]
print(max_distance(arr))  # Output: 5
