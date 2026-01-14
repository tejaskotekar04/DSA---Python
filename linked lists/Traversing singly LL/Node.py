# Define Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Iterative traversal of linked list
def print_list(head):
    curr = head
    while curr:
        print(curr.data, end=" -> " if curr.next else "\n")
        curr = curr.next

# ------------------------
# Creating nodes and linking them
head = Node(2)          # Head node
second = Node(3)        # Second node
third = Node(5)         # Third node
fourth = Node(6)        # Fourth node

# Linking nodes
head.next = second
second.next = third
third.next = fourth

# The linked list is now: 2 -> 3 -> 5 -> 6
print_list(head)
