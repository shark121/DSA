class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head):
        self.head = head


n1 = Node(3, None)


n2 = Node(4, None)
n3 = Node(6, n2)
n4 = Node(5, n3)

n5 = Node(3, None)
n6 = Node(4, n5)
n7 = Node(2, n6)


def add_two(h1, h2):
    c1 = h1
    n1 = ""

    c2 = h2
    n2 = ""

    while c1 is not None:
        n1 += str(c1.val)
        c1 = c1.next

    # n1 = int(n1[::-1])

    while c2 is not None:
        n2 += str(c2.val)
        c2 = c2.next

    n1 = int(n1[::-1])
    n2 = int(n2[::-1])

    s_rev = str(n1+n2)[::-1]

    print(s_rev)

    head = Node(int(s_rev[0]),None)
    curr = head

    for el in s_rev[1::]:
        curr.next = Node(int(el), None)
        curr = curr.next


    return head


print(add_two(n7, n4).val)