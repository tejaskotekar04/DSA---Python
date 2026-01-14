# A simple implementation of a single-dimensional array with:
# 1. Insert
# 2. Traverse
# 3. Search
# 4. Delete


class SingleDimensionArray:
    def __init__(self, size):
        # Create an array filled with None (represents empty cells)
        self.arr = [None] * size

    # Insert a value at a given index
    def insert(self, index, value):
        if index < 0 or index >= len(self.arr):
            print("Invalid index!")
            return

        if self.arr[index] is None:
            self.arr[index] = value
            print("Successfully inserted")
        else:
            print("This cell is already occupied")

    # Traverse the array (print all elements)
    def traverse(self):
        print("Array elements:")
        for value in self.arr:
            print(value, end=" ")
        print()

    # Search for a value in the array
    def search(self, value):
        for i in range(len(self.arr)):
            if self.arr[i] == value:
                print("Value found at index", i)
                return
        print("Value not found")

    # Delete a value at a given index
    def delete(self, index):
        if index < 0 or index >= len(self.arr):
            print("Invalid index!")
            return

        self.arr[index] = None
        print("Value deleted successfully")
