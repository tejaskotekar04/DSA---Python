# Define the Node class
class Node:
    def __init__(self, data):
        self.data = data  # store the value
        self.next = None  # pointer to the next node

# Function to insert a new node at the beginning
def push(head, new_data):
    new_node = Node(new_data)  # 1. Create new node
    new_node.next = head       # 2. Link new node to existing list
    head = new_node            # 3. Update head
    return head                # 4. Return new head

# Function to insert a new node at the end
def append(head, new_data):
    new_node = Node(new_data)  # Create new node
    new_node.next = None       # It will be the last node

    if head is None:           # If list is empty
        return new_node        # New node becomes the head

    # Traverse to the last node
    last = head
    while last.next:
        last = last.next

    last.next = new_node       # Link last node to new node
    return head                # Return head

# Function to print the linked list
def print_list(head):
    temp = head
    count = 0
    while temp:
        print(temp.data, end=" -> " if temp.next else "\n")
        temp = temp.next
        count += 1
    print("No. of elements in the linked list:", count)

# -----------------------
# Example usage
head = None

head = push(head, 79)
head = push(head, 5)
head = push(head, 7)
head = push(head, -3)
# List: -3 -> 7 -> 5 -> 79

head = append(head, 90)
# List: -3 -> 7 -> 5 -> 79 -> 90

print_list(head)
