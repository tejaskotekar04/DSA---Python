# Write a Python program to perform Linear Search on an array.
# Approach:
# 1. Traverse the array from the beginning.
# 2. Compare each element with the target value.
# 3. If a match is found → print the index and stop.
# 4. If the loop ends without a match → print "not found".


def linear_search(arr, value):
    # Traverse through each element in the array
    for i in range(len(arr)):
        if arr[i] == value:
            # If the value is found, print the index and exit the function
            print("Value found at index of", i)
            return
    
    # If the value is not found after checking all elements
    print(value, "is not found")


# Main part
int_array = [1, 2, 3, 4, 5, 6]
linear_search(int_array, 6)
