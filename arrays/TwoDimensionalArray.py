# A simple implementation of a 2D array with basic operations:
# 1. Insert a value
# 2. Access a cell
# 3. Traverse the array
# 4. Search for a value
# 5. Delete a value

class TwoDimensionalArray:
    def __init__(self, rows, cols):
        # Create a 2D array filled with None (represents empty cells)
        self.arr = [[None for _ in range(cols)] for _ in range(rows)]

    # Insert a value at a specific row and column
    def insert(self, row, col, value):
        if row < 0 or row >= len(self.arr) or col < 0 or col >= len(self.arr[0]):
            print("Invalid index for 2D array")
            return

        if self.arr[row][col] is None:
            self.arr[row][col] = value
            print("The value is successfully inserted")
        else:
            print("This cell is already occupied")

    # Access the value at a specific row and column
    def access(self, row, col):
        print(f"\nAccessing Row#{row}, Col#{col}")
        if row < 0 or row >= len(self.arr) or col < 0 or col >= len(self.arr[0]):
            print("Invalid index for 2D array")
        else:
            print("Cell value is:", self.arr[row][col])

    # Traverse the entire 2D array and print values
    def traverse(self):
        print("2D Array Contents:")
        for row in self.arr:
            for val in row:
                print(val, end="  ")
            print()

    # Search for a specific value in the 2D array
    def search(self, value):
        for row_index, row in enumerate(self.arr):
            for col_index, val in enumerate(row):
                if val == value:
                    print(f"Value is found at row: {row_index} Col: {col_index}")
                    return
        print("Value is not found")

    # Delete the value at a specific row and column
    def delete(self, row, col):
        if row < 0 or row >= len(self.arr) or col < 0 or col >= len(self.arr[0]):
            print("This index is not valid for array")
        else:
            print(f"Successfully deleted: {self.arr[row][col]}")
            self.arr[row][col] = None
