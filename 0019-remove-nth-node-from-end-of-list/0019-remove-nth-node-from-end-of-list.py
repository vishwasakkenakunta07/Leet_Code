# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy=ListNode(-1)
        dummy.next=head
        s=dummy
        f=dummy
        for i in range(n):
            f = f.next
        while(f.next):
            s=s.next
            f=f.next
        s.next=s.next.next
        return dummy.next


        
        