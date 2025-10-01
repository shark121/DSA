from typing import List
class Node:
    def __init__(self, value, next):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self, head:Node):
        self.head = head

    def remove(self):
        return delete_duplicates(self.head)


def create_list(els:List):
    ll = LinkedList(Node(els[0], None))
    curr = ll.head
    for el in els[1:]:
        curr.next = Node(el)
        curr = curr.next
    return ll


def delete_duplicates(head: Node):
    s = []
    curr = head
    prev = None
    while curr is not None:
        if curr.value in s:
            prev.next = curr.next
            curr = curr.next
        else:
            b = curr
            s.append(curr.value)
            curr = curr.next
            prev = b

    return head

