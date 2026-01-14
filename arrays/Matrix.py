# Write a Python program to rotate a square matrix (n x n) by 90 degrees clockwise in-place.
# Approach:
# 1. Check if the matrix is empty or not square.
# 2. Rotate the matrix layer by layer (from outer layer to inner layer).
# 3. For each layer, swap elements in groups of four.


def rotate(matrix):
    # Check if matrix is empty or not square
    if len(matrix) == 0 or len(matrix) != len(matrix[0]):
        return False

    n = len(matrix)

    # Loop through each layer (from outer to inner)
    for layer in range(n // 2):
        first = layer
        last = n - 1 - layer

        # Rotate elements in the current layer
        for i in range(first, last):
            offset = i - first

            # Save top element
            top = matrix[first][i]

            # Left -> Top
            matrix[first][i] = matrix[last - offset][first]

            # Bottom -> Left
            matrix[last - offset][first] = matrix[last][last - offset]

            # Right -> Bottom
            matrix[last][last - offset] = matrix[i][last]

            # Top -> Right
            matrix[i][last] = top

    return True


# Main part
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

rotate(matrix)

# Print rotated matrix
for row in matrix:
    print(row)
