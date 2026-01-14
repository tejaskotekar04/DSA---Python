# Recursive function to convert decimal to octal
def decimal_to_octal(decimal):
    # Base case: if decimal is 0, return 0
    if decimal == 0:
        return 0
    # Recursive call: divide by 8 and append the remainder
    return decimal_to_octal(decimal // 8) * 10 + decimal % 8


# --------- Input Handling ---------
decimal = int(input("Enter a decimal number: "))

# Call the recursive function
octal = decimal_to_octal(decimal)

print("Octal representation:", octal)
