def is_power_of_two(n):
    # A number <= 0 cannot be a power of 2
    if n <= 0:
        return False

    # Keep dividing n by 2 while it is even
    while n % 2 == 0:
        n = n // 2  # Use integer division in Python

    # After dividing, if we reach 1 → it is a power of 2
    return n == 1

# -------- Example --------
n = 8
result = is_power_of_two(n)
print(f"{n} is power of two? {result}")
