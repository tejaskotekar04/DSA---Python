def print_n_to_1(n):
    # Base case: stop when n reaches 0
    if n > 0:
        print(n, end=' ')      # Print first
        print_n_to_1(n - 1)    # Then make recursive call

# -------- Example --------
n = 10
print_n_to_1(n)
