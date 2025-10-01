from typing import Optional


class Node:
    def __init__(self, value: int, nextNode=None):
        self.value = value
        self.nextNode = nextNode


def getAll(h):
    curr = h
    number_str = ""
    while curr is not None:
        number_str += str(curr.value)
        curr = curr.nextNode
    return int(number_str[::-1])


def strToList(string: str):
    n = None
    for el in string:
        curr = Node(int(el), n)
        n = curr
    return n


class LinkedList:
    def __init__(self, head):
        self.head = head

    def deleteNode(self, prev: Node, curr: Node):
        if prev is None:
            self.head = curr.nextNode
        else:
            prev.nextNode = curr.nextNode

    def addAll(self, l2):
        res_1 = getAll(l2.head)
        res_2 = getAll(self.head)
        s = res_2 + res_1
        print(s)
        return s


n1 = Node(3, None)
n2 = Node(4, n1)
n3 = Node(4, None)
n4 = Node(6, n3)
n5 = Node(5, n4)

n6 = Node(3, None)
n7 = Node(4, n6)
n8 = Node(2, n7)

l = LinkedList(n8)
l2 = LinkedList(n5)

res = l2.addAll(l)

# print(res)

h = strToList(str(res))

