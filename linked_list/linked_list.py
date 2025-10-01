# Definition for singly-linked list.

from typing import Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        if curr is None:
            return  None

        while curr and curr.next is not None :
            if curr.val == curr.next.val:
                curr.next = curr.next.next
            else:
                curr = curr.next
                # curr = curr.next
                # print(curr.val)
        return  head


n1 = ListNode(5, None)
n2 = ListNode(6, n1)
n3 = ListNode(7, n2)

l = Solution()

print(l.deleteDuplicates(n3).val)
