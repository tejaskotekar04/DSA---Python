def is_subset(a, b):
    """
    Function to check if array b is a subset of array a
    """
    # Convert array a into a set for fast lookup
    a_set = set(a)

    # Check each element in b
    for num in b:
        if num not in a_set:
            return False  # If any element of b is missing in a, return False

    return True  # All elements of b are found in a


# ---------------- Example ----------------
a = [11, 1, 13, 21, 3, 7]
b = [11, 3, 7, 1]

if is_subset(a, b):
    print("true")
else:
    print("false")
