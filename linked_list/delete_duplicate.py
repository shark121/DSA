from typing import Optional

class Node:
    def __init__(self, val, nextNode):
        self.val = val
        self.next = nextNode


class LinkedList:

    def __init__(self, head: Node):
        self.head = head
        self.vals = set()

    def delete(self, prev=None, curr=None):
        if prev is None:
            self.head = curr.next
            return

        prev.next = curr

    def delete_duplicates(self):
        curr = self.head
        prev = None
        self.vals = set()

        while curr is not None:
            if curr.val in self.vals:
                self.delete(prev, curr)
                prev.next = curr.next
            else:
                self.vals.add(curr.val)
                curr = curr.next
            prev = curr

        return





n1 = Node(3, None)
n2 = Node(4, n1)
n3 = Node(5, n2)
n4 = Node(6, n3)
n5 = Node(7, n4)
n6 = Node(8, n5)
n7 = Node(9, n6)
n8 = Node(10, n7)

l = LinkedList(n8)