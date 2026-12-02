# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy
        n1 = list1
        n2 = list2
        while n1 is not None and n2 is not None:
            if n1.val <= n2.val:
                tail.next = n1
                n1 = n1.next
            else:
                tail.next = n2
                n2 = n2.next
            tail = tail.next
        
        tail.next = n1 if n1 is not None else n2
        return dummy.next