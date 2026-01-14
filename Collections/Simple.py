# Creating a list
list1 = []

# Add elements to the list
list1.append(1)
list1.append(2)
list1.append(3)
print("List:", list1)

# Access elements from the list (index starts at 0)
element = list1[2]
print("Accessed element:", element)

# Remove elements from the list (by index)
removed_element = list1.pop(1)  # Removes element at index 1
print("Removed element:", removed_element)

# Print final list
print("Updated List:", list1)
