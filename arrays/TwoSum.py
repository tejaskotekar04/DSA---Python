# Problem: Find indices of two numbers in an array that add up to a target
# Approach: Brute force - check all pairs

class TwoSum:
    def two_sum(self, nums, target):
        # Loop through each element
        for i in range(len(nums)):
            # Loop through elements after i
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]  # Return indices as a list
        return []  # Return empty list if no solution found


# Example usage
obj = TwoSum()

# Example 1
nums1 = [2, 7, 11, 15]
target1 = 9
result1 = obj.two_sum(nums1, target1)
print("Output:", result1)  # Output: [0, 1]

# Example 2
nums2 = [3, 2, 4]
target2 = 6
result2 = obj.two_sum(nums2, target2)
print("Output:", result2)  # Output: [1, 2]
