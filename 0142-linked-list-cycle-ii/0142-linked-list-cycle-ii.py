# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # temp=head
        # d ={}
        # while(temp):
        #     if(temp not in d):
        #         d[temp] = 1
        #         temp = temp.next
        #     else:
        #         return temp
        # return None
        if head == None or head.next == None:
            return None

        s = head
        f = head

        while f and f.next:
            s = s.next
            f = f.next.next

            if s == f:
                s = head

                while s != f:
                    s = s.next
                    f = f.next

                return s

        return None
        