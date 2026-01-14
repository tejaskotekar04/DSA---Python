MAX = 1000
# HashTable[x][0] for positive numbers, HashTable[x][1] for negative numbers
HashTable = [[False, False] for _ in range(MAX + 1)]

# Search method
def search(x):
    if x >= 0:
        return HashTable[x][0]
    else:
        return HashTable[abs(x)][1]

# Insert method
def insert(arr):
    for num in arr:
        if num >= 0:
            HashTable[num][0] = True
        else:
            HashTable[abs(num)][1] = True

# Main
arr = [-1, 9, 2, -5, 3, 1]
insert(arr)

find = -1
if search(find):
    print("Element is present")
else:
    print("Element is not present")
