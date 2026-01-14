# Node class for doubly linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

# Function to print the doubly linked list
def print_list(head):
    current = head
    count = 0
    while current:
        print(current.data)
        current = current.next
        count += 1
    print("No. of elements in the doubly linked list:", count)

# Function to insert a new node at the beginning
def push(head, new_data):
    new_node = Node(new_data)
    new_node.next = head  # Next of new node is current head
    new_node.prev = None  # Prev of new node is None

    if head is not None:
        head.prev = new_node  # Update prev of old head

    head = new_node  # Move head to point to the new node
    return head

# Example usage
head = None
head = push(head, 4)
head = push(head, 11)
head = push(head, -3)  # List: -3 <-> 11 <-> 4

print_list(head)
