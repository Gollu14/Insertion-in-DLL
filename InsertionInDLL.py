class Node:
    def __init__(self, data):
        self. data = data
        self.prev = None #address of the previous node
        self.next = None #address of the next node
        
class DoublyLL:
    def __init__(self):
        self.head = None
        
        
    def insert_beg(self, data):
        nb = Node(data)
        nb.next = self.head
        self.head = nb
        
    def insert_end(self, data):
        ne = Node(data)
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = ne
        ne.prev = temp
        
    def display(self):
        if self.head == None:
            print("List is empty")
        else:
            temp = self.head
            while temp:
                print(temp.data, "-->", end= " ")
                temp = temp.next
                

#driver code
l = DoublyLL()
n = Node(1)
l.head = n
n1 = Node(2)
n.next = n1
n2 = Node(3)
n1.prev = n
n1.next = n2
l.display()
print(end='\n')
l.insert_beg(10)
l.display()
print(end='\n')
l.insert_end(10)
l.display()