# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        head = l1
        prev = None
        carry = 0

        # 1. Add overlapping digits in-place on l1
        while l1 and l2:
            s = l1.val + l2.val + carry
            if s >= 10:
                l1.val = s - 10
                carry = 1
            else:
                l1.val = s
                carry = 0
            prev = l1
            l1 = l1.next
            l2 = l2.next

        # 2. If l2 is longer, splice its remaining tail onto l1
        if l2:
            prev.next = l2
            l1 = l2

        # 3. Propagate carry only while needed, then exit immediately
        if carry:
            while l1:
                if l1.val == 9:
                    l1.val = 0
                    prev = l1
                    l1 = l1.next
                else:
                    l1.val += 1
                    return head
            prev.next = ListNode(1)

        return head
