def add_digits(num):
    """
    Repeatedly add all digits of num until it becomes a single digit.
    """
    # Keep looping until num has only one digit
    while num >= 10:
        sum_digits = 0

        # Add all digits of num
        while num > 0:
            sum_digits += num % 10  # Add the last digit
            num //= 10               # Remove the last digit

        num = sum_digits  # Update num with sum of digits

    return num


# Example usage
print(add_digits(38))  # Output: 2
