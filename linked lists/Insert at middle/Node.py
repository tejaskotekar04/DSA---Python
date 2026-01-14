# Define Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Insert a new node at the beginning
def push(head, new_data):
    new_node = Node(new_data)
    new_node.next = head
    head = new_node
    return head

# Insert a new node after a given node
def insert_after(prev_node, new_data):
    if prev_node is None:
        print("The given previous node cannot be None")
        return

    new_node = Node(new_data)
    new_node.next = prev_node.next  # Link new node to the next of previous node
    prev_node.next = new_node       # Link previous node to the new node

# Print the linked list
def print_list(head):
    temp = head
    count = 0
    while temp:
        print(temp.data, end=" -> " if temp.next else "\n")
        temp = temp.next
        count += 1
    print("No. of elements in the linked list:", count)

# ------------------------
# Example usage
head = None

head = push(head, 5)   # List: 5
head = push(head, 7)   # List: 7 -> 5
head = push(head, -3)  # List: -3 -> 7 -> 5

insert_after(head.next, 79)  # Insert 79 after node with value 7
# List: -3 -> 7 -> 79 -> 5

print_list(head)
