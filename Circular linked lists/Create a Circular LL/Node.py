# Node class for circular linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None  # Initially points to None

    # Method to print circular linked list from any starting node
    def print_circular_list(self, first):
        if first is None:
            return

        temp = first
        print(temp.data)  # Print first node
        temp = temp.next

        # Continue until we reach the first node again
        while temp != first:
            print(temp.data)
            temp = temp.next


# Creating the circular linked list
head = Node(1)
second = Node(2)
third = Node(3)
fourth = Node(4)
fifth = Node(5)
sixth = Node(6)

# Linking nodes
head.next = second
second.next = third
third.next = fourth
fourth.next = fifth
fifth.next = sixth
sixth.next = head  # Making it circular

# Print the circular linked list starting from head
head.print_circular_list(head)
