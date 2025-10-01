from typing import Optional, List


class Node:
    def __init__(self, value, next):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self, head: Optional[Node]):
        self.head = head


def swap(x, y):
    x, y = y, x


def append(l:LinkedList, els:List):
    if els == []:
        return

    if l.head is None:
        l.head = Node(els[0])
        curr = l.head
        for el in els[1::]:
            curr.next = Node(el)
            curr = curr.next

    else:
        curr = l.head
        while curr.next is not None:
            curr = curr.next

        for el in els:
            curr.next = Node(el)
            curr = curr.next








def merge(l1, l2):
    curr = l1
    ll = LinkedList(None)
    while curr is not None:
        if ll.head is None:
            ll.head = curr
        else:
            ll.head.next = curr


n1 = Node(3, None)
n2 = Node(4, n1)

n3 = Node(4, None)
n4 = Node(6, n3)
n5 = Node(5, n4)

n6 = Node(3, None)
n7 = Node(4, n6)
n8 = Node(2, n7)


l1 =  LinkedList(n8)
print(append(l1).value)
