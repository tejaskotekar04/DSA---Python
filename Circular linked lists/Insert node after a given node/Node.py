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
    print("The number of elements in doubly linked list are:", count)

# Function to insert a node at the beginning
def push(head, new_data):
    new_node = Node(new_data)
    new_node.next = head
    new_node.prev = None

    if head is not None:
        head.prev = new_node

    head = new_node
    return head

# Function to insert a node after a given node
def insert_after(prev_node, new_data):
    if prev_node is None:
        print("The given previous node can't be None")
        return

    new_node = Node(new_data)
    new_node.next = prev_node.next
    prev_node.next = new_node
    new_node.prev = prev_node

    if new_node.next is not None:
        new_node.next.prev = new_node

# Example usage
head = None
head = push(head, 4)       # List: 4
head = push(head, 11)      # List: 11 <-> 4
head = push(head, -3)      # List: -3 <-> 11 <-> 4

insert_after(head.next, 10)  # Insert 10 after 11
# Final List: -3 <-> 11 <-> 10 <-> 4

print_list(head)
