
class Node:
    def __init__(self, val, next):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head):
        self.head = head


def merge_two(h1, h2):
    head = h1
    curr = h1
    curr_2 = h2
    prev = None

    while curr is not None:
        next1 = curr.next
        next2 = curr_2.next

        if next1 is None:
            curr.next = next2
            break

        curr = next2
        curr_2 = next1

    return head





print(merge_two())