# Write a Python program to check if an array contains any duplicate values.
# Approach: Compare each element with every other element using nested loops.
# If any two elements are equal, return True. Otherwise, return False.


def contains_duplicate(arr):
    # Outer loop goes through each element
    for i in range(len(arr)):
        # Inner loop compares the current element with the remaining elements
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j]:
                # If any two elements are the same, a duplicate exists
                return True
    # If no duplicates are found after checking all elements
    return False


# Main part
int_array = [1, 2, 3, 1]
result = contains_duplicate(int_array)
print(result)
