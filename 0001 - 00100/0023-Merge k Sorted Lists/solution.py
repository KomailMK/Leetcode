from operator import attrgetter


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(
        self,
        lists: list[ListNode | None],
        _get_val=attrgetter("val"),
        _filter=filter,
    ) -> ListNode | None:
        non_empty = list(_filter(None, lists))
        if not non_empty:
            return None
        if len(non_empty) == 1:
            return non_empty[0]

        nodes = []
        append = nodes.append
        for node in non_empty:
            while node:
                append(node)
                node = node.next

        nodes.sort(key=_get_val)

        it = iter(nodes)
        prev = head = next(it)
        for node in it:
            prev.next = node
            prev = node
        prev.next = None

        return head
