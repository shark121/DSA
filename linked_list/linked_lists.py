
class Node:
    def __init__(self, val, next):
        self.val = val
        self.next = next


def remove_duplicates(head :Node):
    curr = head
    prev = None
    seen = set()

    while curr:
        if curr.val in seen:
            curr = curr.next
            prev.next = curr
        else:
            seen.add(curr.val)
            prev = curr
            curr = curr.next

    return head


def reverse(head : Node):
    curr = head
    prev = None

    while curr:
        n = curr.next
        curr.next = prev
        prev = curr
        curr = n

    return prev

def merge_two(h1 : Node , h2: Node):
    dummy = Node(0, None)
    tail = dummy
    c1 = h1
    c2 = h2

    while c1 and c2:
        if c1.val < c2.val:
            tail.next = c1
            c1 = c1.next
        else:
            tail.next = c2
            c2 = c2.next

        tail = tail.next

    tail.next = c1 or c2

    return dummy.next


def ll_cycle(head : Node):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if fast == slow:
            return True

    return False

def ll_middle(head:Node):
    slow = head
    fast = head

    while fast and fast.next:
        fast = fast.next.next
        slow = slow.next

    return slow


def remove_nth(head : Node, n : int):
    slow = head
    fast = head
    f = 0
    s = 0

    while fast:
        f += 1
        fast = fast.next

    res = f - n

    while s < res - 1:
        slow = slow.next
        s += 1

    if slow and slow.next:
        slow.next = slow.next.next
    else:
        slow.next = None

    return head






