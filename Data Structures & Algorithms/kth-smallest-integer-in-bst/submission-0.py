# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        n = 0
        stack = []
        cur = root

        # implements the in-order traversal for a BST
        while cur or stack:

            # traverses the left subtree
            while cur:
                stack.append(cur)
                cur = cur.left
            
            # processes the current node
            cur = stack.pop()
            n += 1

            # if n = k, we have found the kth smallest element
            if n == k:
                return cur.val
            
            # traverses the right sub tree
            cur = cur.right
            