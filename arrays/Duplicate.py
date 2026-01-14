# Write a Python program to remove duplicate elements from an array.
# Approach:
# 1. Create a new list to store unique elements.
# 2. For each element, check if it appears again later in the array.
# 3. If it is NOT a duplicate, add it to the new list.
# 4. Finally, return the list containing only unique values.


def remove_duplicates(arr):
    n = len(arr)
    unique_array = []
    
    # Traverse through each element
    for i in range(n):
        is_duplicate = False
        
        # Check if the current element appears again later in the array
        for j in range(i + 1, n):
            if arr[i] == arr[j]:
                is_duplicate = True
                break
        
        # If not a duplicate, add it to the unique list
        if not is_duplicate:
            unique_array.append(arr[i])
    
    return unique_array


# Main part
input_array = [1, 2, 3, 2, 4, 5, 1, 6, 5]  # Example array with duplicates
result_array = remove_duplicates(input_array)  # Remove duplicates
print("Array after removing duplicates:", result_array)
