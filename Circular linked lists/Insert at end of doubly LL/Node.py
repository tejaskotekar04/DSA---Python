# Node class for a doubly linked list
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
    print("The number of elements in doubly linked list are:", count)

# Function to insert a node at the beginning
def push(head, new_data):
    new_node = Node(new_data)  # Create new node
    new_node.next = head        # Point next to current head
    new_node.prev = None        # Previous of new node is None

    if head is not None:
        head.prev = new_node    # Update previous of old head

    head = new_node             # New node becomes head
    return head

# Function to insert a node at the end
def append(head, new_data):
    new_node = Node(new_data)   # Create new node
    new_node.next = None
    new_node.prev = None

    if head is None:
        return new_node         # If list is empty, new node becomes head

    # Traverse to the last node
    last = head
    while last.next is not None:
        last = last.next

    last.next = new_node        # Link last node to new node
    new_node.prev = last        # Link new node back to last
    return head                 # Head remains unchanged

# Example usage
head = None
head = push(head, 4)      # List: 4
head = push(head, 11)     # List: 11 <-> 4
head = push(head, -3)     # List: -3 <-> 11 <-> 4

head = append(head, 9)    # List: -3 <-> 11 <-> 4 <-> 9

# Print the list
print_list(head)
