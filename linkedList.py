class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
         self.head = None
         self.size = 0
    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next != None:
                current = current.next
            current.next = new_node
        self.size += 1    
    def remove_last(self):
        if self.head == None:
            return None
        elif self.head.next == None:
            point = self.head
            self.head = None
            self.size = self.size - 1
            return point
        else:
            current = self.head
            while current.next.next:
                current = current.next
            temp = current.next
            current.next = None
            self.size -= 1
            return temp.data
    def show(self):
        current = self.head
        if current == None:
            print("Pile is empty.")
        else:
            while current:
                print(current.data)
                current = current.next