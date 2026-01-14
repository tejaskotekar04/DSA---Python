# Write a Python program to find the frequency of each character in a given string.
# Approach: Convert the string to a list of characters, sort the list,
# and then count the frequency of each character by iterating through the sorted list.

s = "XXYYZ"

# Convert the string into a list of characters
chars = list(s)

# Sort the character list
chars.sort()

count = 1   # We start counting from 1 because we have at least one occurrence of the first character

# Iterate through the list starting from index 1
for i in range(1, len(chars)):
    if chars[i] == chars[i - 1]:
        # If current character is same as previous, increase count
        count += 1
    else:
        # If different, print the previous character and its count
        print(chars[i - 1], count, sep="", end="")
        count = 1   # Reset count for new character

# Print the last character and its count
print(chars[-1], count, sep="", end="")
