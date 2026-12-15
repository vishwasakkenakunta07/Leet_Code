class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if head == None or head.next == None:
            return None

        s = head
        f = head
        prev = None

        while f != None and f.next != None:
            prev = s
            s = s.next
            f = f.next.next

        prev.next = s.next

        return head