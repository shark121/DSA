class Node:
    def __init__(self, val, next):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head):
        self.head = head


def merge(l1: Node, l2: Node) -> Node:
    if not l1:
        return l2

    if not l2:
        return  l1


    h = l1
    curr = l1
    curr_2 = l2
    while curr_2 is not None and curr is not None:

        n1 = curr.next
        n2 = curr_2.next

        b = curr.next
        curr.next = curr_2
        curr_2.next = b

        curr = n1
        curr_2 = n2

    return h
