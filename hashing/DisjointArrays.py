# Function to check if two arrays are disjoint
def are_disjoint(a, b):
    # Create a set with all elements of array a
    set_a = set(a)

    # Check if any element of b exists in set_a
    for num in b:
        if num in set_a:
            return False  # Found a common element

    # No common elements found
    return True

# Example usage
a = [12, 34, 11, 9, 3]
b = [7, 2, 1, 5]

if are_disjoint(a, b):
    print("True")
else:
    print("False")
