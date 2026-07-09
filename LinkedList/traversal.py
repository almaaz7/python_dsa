from turtle import heading


class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_head(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self,data):

        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return
        
        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def print(self):
        current = self.head
        while current:
            print(current.data, end=' ')
            current = current.next
        print()

    def delete(self, data):
        current = self.head

        delete_node = None

        while current.next:
            if current.next.data == data:
                delete_node = current
            current = current.next

        delete_node.next = delete_node.next.next

    def reverse_linked_list(self):
        prev = None
        current = self.head
        
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

        

llist = LinkedList()

first = Node(10)
second = Node(20)
third = Node(30)
fourth = Node(40)

llist.head = first
first.next = second
second.next = third
third.next = fourth

llist.print()

llist.reverse_linked_list()

llist.print()



