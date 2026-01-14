# Function to calculate sum of digits recursively
def sum_of_digits(num):
    # Base case: if number is 0, sum is 0
    if num == 0:
        return 0
    # Recursive case: last digit + sum of remaining digits
    return num % 10 + sum_of_digits(num // 10)

# -------- Example --------
number = 38
result = sum_of_digits(number)
print(result)
