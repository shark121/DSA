
class Node:
    def __init__(self, val, left, right):
        self.val: int = val
        self.left: Node = left
        self.right: Node = right

def validate(head:Node):
    curr = head

    if curr.left.val < curr.val < curr.right.val:
        return validate(curr.left) and validate(curr.right)
    else:
        return False


print(validate())