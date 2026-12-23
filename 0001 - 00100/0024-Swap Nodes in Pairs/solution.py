# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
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
