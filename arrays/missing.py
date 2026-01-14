# Write a Python program to find the missing number in an array.
# The array contains numbers from 1 to n, with exactly one number missing.
# Approach:
# 1. Calculate the expected sum of numbers from 1 to n using the formula: n*(n+1)//2
# 2. Calculate the actual sum of elements in the array.
# 3. The missing number = expected sum - actual sum.


def find_missing_number_in_array(arr):
    # n is one more than the length of the array (since one number is missing)
    n = len(arr) + 1

    # Calculate expected sum of numbers from 1 to n
    expected_sum = (n * (n + 1)) // 2

    # Calculate actual sum of the elements in the array
    actual_sum = 0
    for number in arr:
        actual_sum += number

    # The missing number is the difference
    return expected_sum - actual_sum


# Main part
my_array = [1, 2, 3, 4, 6]
missing_number = find_missing_number_in_array(my_array)
print(missing_number)
