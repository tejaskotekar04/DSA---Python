# Write a Python program to remove duplicates from a sorted array in-place.
# The function returns the new length of the array after removing duplicates.
# Approach (Two-Pointer Technique):
# 1. Use one pointer (i) to track the position of the last unique element.
# 2. Use another pointer (j) to scan through the array.
# 3. When a new unique element is found, move it to the next position.
# 4. Return the count of unique elements.


def remove_duplicates(nums):
    # If the list is empty, return 0
    if len(nums) == 0:
        return 0

    i = 0  # Pointer for the position of the last unique element

    # Traverse the array starting from index 1
    for j in range(1, len(nums)):
        if nums[j] != nums[i]:
            i += 1
            nums[i] = nums[j]  # Place the new unique element in the correct position

    # The new length of the array with unique elements
    return i + 1


# Main part
nums = [1, 1, 1, 2]  # Input array

length = remove_duplicates(nums)  # Call the method

print("Output:", length)  # Print the new length
