# You are given an array:
# [2, 3, 3, 3, 2, 2, 6, 4, 4, 4, 4]
# You have to find the number of valid blocks in the array.
# A valid block is:
# A group of consecutive identical elements where:
# (number of times the element appears) == (the element value)
#
# Example:
# 3,3,3 → valid (3 appears 3 times consecutively)
# 2,2 → valid (2 appears 2 times consecutively)
# 4,4,4,4 → valid (4 appears 4 times consecutively)


arr = [2, 3, 3, 3, 2, 2, 6, 4, 4, 4, 4]

blocks = 0
i = 0

# Outer loop: moves through the array block by block
while i < len(arr):
    current = arr[i]   # Store the current element
    count = 0          # Count how many times it appears consecutively

    # Inner loop: count consecutive identical elements
    while i < len(arr) and arr[i] == current:
        count += 1
        i += 1

    # Check if element value == its consecutive count
    if current == count:
        blocks += 1

print(blocks)
