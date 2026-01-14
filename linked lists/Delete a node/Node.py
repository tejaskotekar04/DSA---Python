# Define a Node class
class Node:
    def __init__(self, data):
        self.data = data  # Store the value
        self.next = None  # Pointer to the next node

# Function to insert a node at the beginning
def push(head, new_data):
    new_node = Node(new_data)  # Create a new node
    new_node.next = head       # Link new node to existing list
    head = new_node            # Update head to new node
    return head

# Function to delete a node by value
def delete_node(head, key):
    # If head node itself holds the key
    if head is not None and head.data == key:
        return head.next

    temp = head
    while temp is not None and temp.next is not None:
        if temp.next.data == key:
            temp.next = temp.next.next  # Bypass the node to delete it
            return head
        temp = temp.next

    return head  # Key not found, return original head

# Function to print the linked list
def print_list(head):
    temp = head
    count = 0
    while temp is not None:
        print(temp.data, end=" -> " if temp.next else "\n")
        temp = temp.next
        count += 1
    print(f"Number of elements in the linked list: {count}")

# -----------------------
# Example usage
head = None
head = push(head, 5)
head = push(head, 7)
head = push(head, -3)
head = push(head, 2)
head = push(head, 9)

print("Original list:")
print_list(head)  # Output: 9 -> 2 -> -3 -> 7 -> 5

# Delete a node
head = delete_node(head, 2)
print("\nAfter deleting 2:")
print_list(head)  # Output: 9 -> -3 -> 7 -> 5
