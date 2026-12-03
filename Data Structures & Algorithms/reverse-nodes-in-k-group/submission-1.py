# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def getKth(self, curr, k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)

        # so we can do:
        # Before: 3 (group prev) -> 4 -> 5 -> 6
        # After : 3 (group prev) -> 6 -> 5 -> 4
        groupPrev = dummy

        while True:
            kth = self.getKth(groupPrev, k)
            if not kth:
                break
            
            # same idea as groupPrev but for the node 
            # at the start of the next group
            groupNext = kth.next
            prev, curr = kth.next, groupPrev.next
            
            # if confused see explanation after the solution
            while curr != groupNext:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            
            # saves the older first node (now last)
            temp = groupPrev.next
            
            # the end of the prev group now points
            # to the new start of the next group
            groupPrev.next = kth
            
            # sets the new group prev to the
            # original first node who is now 
            # at the end of the group
            groupPrev = temp

        return dummy.next