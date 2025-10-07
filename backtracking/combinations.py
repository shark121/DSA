def combinations(arr, idx=0, globe=[]):
    if len(arr) == 1:
        return [arr]

    x = []
    for i in range(len(arr)):
        el = arr[i]
        new = arr[:i] + arr[i + 1::]
        res = combinations(new, idx, globe)
        res.append(res[-1] + [el])
        x += res

    return x


print(combinations([1, 2, 3,4, ]))



class Node:
     def __init__(self, val, left, right):
         self.val = val
         self.left = left
         self.right = right


def invert(curr:Node):
    if curr:
        curr.left, curr.right =  curr.right, curr.left
        invert(curr.left)
        invert(curr.right)
def m(root : Node):
    if root is None:
        return 0

    r = m(root.right)
    l = m(root.left)

    if r is False or l is False or abs(r - l) > 1 :
        return False
    else:
        return r + 1





