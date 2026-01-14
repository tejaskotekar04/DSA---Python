# Recursive function to find minimum insertions
def min_insertions(s, l, h):
    # Base case: if left index >= right index, it's already a palindrome
    if l >= h:
        return 0

    # If characters at the ends are the same, no insertion needed here
    if s[l] == s[h]:
        return min_insertions(s, l + 1, h - 1)

    # Otherwise, insert at beginning or end, choose minimum
    return min(min_insertions(s, l + 1, h),
               min_insertions(s, l, h - 1)) + 1

# Helper function
def find_min_insertions(s):
    return min_insertions(s, 0, len(s) - 1)

# --------- Example Run ---------
s = "geeks"
print("Minimum insertions needed:", find_min_insertions(s))
