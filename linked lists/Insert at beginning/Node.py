# Define a Node class
class Node:
    def __init__(self, data):
        self.data = data  # Store the value
        self.next = None  # Pointer to the next node

# Function to insert a new node at the beginning
def push(head, new_data):
    new_node = Node(new_data)  # 1. Create a new node
    new_node.next = head       # 2. Link new node to existing list
    head = new_node            # 3. Update head reference
    return head                # 4. Return new head

# Function to print the linked list
def print_list(head):
    temp = head
    count = 0
    while temp is not None:
        print(temp.data)
        temp = temp.next
        count += 1
    print("No. of elements in the linked list:", count)

# -----------------------
# Example usage
head = None          # Initially head is None
head = push(head, 5) # List becomes: 5 -> None
head = push(head, 10) # List becomes: 10 -> 5 -> None

print_list(head)     # Prints: 10, then 5, then the count
