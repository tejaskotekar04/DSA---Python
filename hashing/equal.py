from collections import Counter

def check_equal(a, b):
    # Check if lengths are different
    if len(a) != len(b):
        return False

    # Use Counter to count occurrences of each element
    count_a = Counter(a)
    count_b = Counter(b)

    # Compare the two counters
    return count_a == count_b


# Example usage
a = [3, 5, 2, 5, 2]
b = [2, 3, 5, 5, 2]

if check_equal(a, b):
    print("True")
else:
    print("False")
