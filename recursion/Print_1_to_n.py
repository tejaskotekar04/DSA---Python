def print_1_to_n(n):
    # Base case: stop recursion when n reaches 0
    if n > 0:
        print_1_to_n(n - 1)  # Recursive call first
        print(n, end=' ')    # Print number after recursive call returns

# -------- Example --------
n = 10
print_1_to_n(n)
