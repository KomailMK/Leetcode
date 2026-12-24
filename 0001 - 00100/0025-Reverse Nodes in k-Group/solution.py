# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if k == 1:
            return head

        if k == 2:
            if not head or not (b := head.next):
                return head
            new_head = b
            while True:
                nxt = b.next
                b.next = head
                if not nxt or not (b := nxt.next):
                    head.next = nxt
                    return new_head
                head.next = b
                head = nxt

        range_k = range(k)
        prev_tail = curr = head
        prev = None
        for _ in range_k:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        new_head = prev

        try:
            while curr:
                group_tail = curr
                prev = None
                for _ in range_k:
                    nxt = curr.next
                    curr.next = prev
                    prev = curr
                    curr = nxt
                prev_tail.next = prev
                prev_tail = group_tail
        except AttributeError:
            curr = prev
            prev = None
            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            prev_tail.next = prev

        return new_head