class Palindrome:
    def is_palindrome(self, x: int) -> bool:
        # Negative numbers are not palindrome
        # Numbers ending with 0 (except 0 itself) are not palindrome
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reversed_half = 0

        # Reverse half of the number
        while x > reversed_half:
            # Add last digit of x to reversed_half
            reversed_half = reversed_half * 10 + x % 10
            # Remove last digit from x
            x //= 10

        # Check if number is palindrome
        # For even length: x == reversed_half
        # For odd length: x == reversed_half // 10 (middle digit ignored)
        return x == reversed_half or x == reversed_half // 10


# ---------------- Example ----------------
solution = Palindrome()

test_numbers = [121, -121, 10, 12321]

for num in test_numbers:
    print(f"{num} is palindrome? {solution.is_palindrome(num)}")
