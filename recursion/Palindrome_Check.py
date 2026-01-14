# Recursive utility function to check if a string is a palindrome
def is_palindrome_util(s, left, right):
    # Base case: if left >= right, we've checked all characters
    if left >= right:
        return True

    # If characters at current positions don't match, not a palindrome
    if s[left] != s[right]:
        return False

    # Move inward: check next characters
    return is_palindrome_util(s, left + 1, right - 1)

# Function to check if a string is a palindrome
def is_palindrome(s):
    return is_palindrome_util(s, 0, len(s) - 1)

# -------- Example --------
s = "abba"
if is_palindrome(s):
    print("Yes")
else:
    print("No")
