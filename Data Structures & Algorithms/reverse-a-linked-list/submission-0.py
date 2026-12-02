# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        prev = None
        nxt = None
        while current is not None:
            nxt = current.next # stores the next value
            current.next = prev # makes the pointer of the current value point to the previous node
            prev = current # moves the list so the prev is current one
            current = nxt # moves the list so the current is the next node

        return prev