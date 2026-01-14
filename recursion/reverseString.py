# Function to reverse a string using recursion
def reverse(s):
    # Base case: if the string is empty, return empty string
    if s == "":
        return s
    # Recursive case: reverse the substring from index 1 to end, then add the first character
    return reverse(s[1:]) + s[0]

# -------- Example --------
string = "Tejas Kotekar"
print(reverse(string))
