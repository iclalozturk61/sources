"""
a = [10, 20, 30]
b = a
c = a.copy()
d = a[:]
print(a is b) #reference karşılaştırması
print(a is c) 
print(a is d)
print(a == b) #değerleri karşılaştırdı
print(a == c)
print(a == d)
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def printList(self):
        if self.head is None:
            print("dizi boş")
            return
        temp = self.head
        while temp is not None:
            print(temp.data, end= "-")
            temp = temp.next
        print()
        return
        
    def insertLast(self, newNode):
        if newNode is None :
            return
        if self.head is None:
            self.head = newNode
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next=newNode
        return

    def insertFirst(self, newNode):
        if newNode is None:
            return
        if self.head is None:
            self.head = newNode
            return
        newNode.next = self.head
        self.head = newNode
        return

    def insertIndex(self, newNode, index):
        if newNode is None:
            return
        if index < 0:
            print("geçersiz index")
            return
        if index == 0:
            self.insertFirst(newNode)
            return
        sayac = 0
        temp = self.head
        while temp is not None:
            if sayac +1 == index:
                newNode.next = temp.next
                temp.next = newNode
                return
            sayac+=1
            temp = temp.next
        print("döngü bitti ulaşılamadı")

    def insertSorted(self, node):
        prev = None
        current = self.head
        if current is None: 
            self.insertFirst(node) 
            return
        while current is not None and current.data < node.data:
            prev = current
            current = current.next
        if prev is None:
            self.insertFirst(node)
            return
        prev.next = node
        node.next = current

    def removeLast(self):
        prev = None
        current = self.head
        if current is None:
            print("liste boş")
            return
        while current.next is not None:
            prev = current
            current = current.next
        if prev is None:
            self.head = None
            return
        prev.next = None
        

        
        
    
        

        


if __name__ == "__main__":
    ll = LinkedList()
    ll.insertLast(Node(1))
    ll.insertFirst(Node(2))
    ll.insertLast(Node(3))
    ll.insertLast(Node(4))
    ll.insertSorted(Node(0))
    
    ll.printList()



    

                
        

        
