
class Node:
    def __init__(self, val, next):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head):
        self.head = head


def reverse(head: Node):
    prev = None
    curr = head

    while curr is not None:
        n = curr.next
        curr.next = prev
        prev = curr
        curr = n

    return prev


