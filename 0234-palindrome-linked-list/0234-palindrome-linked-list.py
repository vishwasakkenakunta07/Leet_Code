class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        s = head
        f = head

        while f and f.next:
            s = s.next
            f = f.next.next

        prev = None
        cur = s

        while cur:
            next = cur.next
            cur.next = prev
            prev = cur
            cur = next

        while prev:
            if head.val != prev.val:
                return False
            head = head.next
            prev = prev.next

        return True