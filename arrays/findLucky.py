# Write a Python program to find the "lucky" integer in an array.
# A lucky integer is defined as a number whose value is equal to its frequency in the array.
# Approach:
# 1. Use a frequency array (size 501) to count occurrences of each number.
# 2. Traverse from the largest number down to 1.
# 3. If a number's value is equal to its frequency → return that number.
# 4. If no such number exists → return -1.


def find_lucky(arr):
    # Create a frequency list of size 501 (assuming values range from 0 to 500)
    numbers = [0] * 501

    # Count frequency of each number in the array
    for j in arr:
        numbers[j] += 1

    # Check from largest to smallest to get the maximum lucky number
    for i in range(500, 0, -1):
        if i == numbers[i]:
            return i

    # If no lucky number is found
    return -1


# Main part
arr = [2, 2, 2, 3]
result = find_lucky(arr)
print(result)
