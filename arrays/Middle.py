# Write a Python program to return the "middle" of an array.
# The middle means all elements except the first and last.
# Approach:
# 1. If the array has 2 or fewer elements, return an empty list.
# 2. Create a new list that excludes the first and last elements.
# 3. Return the new list.


def middle(array):
    # If the array has 2 or fewer elements, return an empty list
    if len(array) <= 2:
        return []

    # Create a new list for the middle elements
    middle_array = []

    # Copy elements excluding the first and last
    index = 1
    while index < len(array) - 1:
        middle_array.append(array[index])
        index += 1

    return middle_array


# Main part
my_array = [1, 2, 3, 4]
middle_array = middle(my_array)

# Print the result
for num in middle_array:
    print(num, end=" ")
