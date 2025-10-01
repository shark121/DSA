class Node:

    def __init__(self, val, next=None):
        self.val = val
        self.next = next


class LinkedList:

    def __init__(self, head: Node):
        self.head = head

    def find_all(self):
        curr = self.head
        while curr.next is not None:
            curr = curr.next
            print(curr.val)

    def reverse(self):
        curr = self.head
        prev = None
        final = None
        while curr is not None:
            b = curr.next
            curr.next = prev
            prev = curr
            curr = b

        self.head = prev
        print()




n1 = Node(3, None)
n2 = Node(4, n1)
n3 = Node(5, n2)
n4 = Node(6, n3)
n5 = Node(7, n4)
n6 = Node(8, n5)
n7 = Node(9, n6)
n8 = Node(10, n7)


ll = LinkedList(n8)

ll.find_all()
ll.reverse()
