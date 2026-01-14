# Write a Python program to check if an array can be divided into pairs
# such that every pair has equal elements.
# Approach:
# 1. Sort the array
# 2. Traverse the array in steps of 2
# 3. Check if each consecutive pair has equal values
# 4. If any pair is not equal → return False
# 5. Otherwise → return True


def divide(nums):
    # Sort the list
    nums.sort()

    # Traverse in steps of 2 to check pairs
    for i in range(0, len(nums), 2):
        # If any adjacent pair is not equal, we cannot divide properly
        if nums[i] != nums[i + 1]:
            return False

    # If all pairs are equal
    return True


# Main part
nums = [3, 2, 3, 2, 2, 2]
result = divide(nums)
print(result)
