#Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head

        while curr:
            # saved the second node into temp
            temp = curr.next
            # now the second node points to None
            curr.next = prev
            # points prev to curr []
            prev = curr
            curr = temp
        
        return prev

        
