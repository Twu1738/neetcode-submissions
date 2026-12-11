# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = root.val
        def dfs(node, maxVal):
            if not node:
                return 0

            maxVal += node.val
            left = dfs(node.left, 0)
            right = dfs(node.right, 0)

            if left > 0:
                maxVal += left
            if right > 0:
                maxVal += right

            self.res = max(self.res, maxVal)
            if left > 0 or right > 0:
                return node.val + max(left, right)
            return node.val 
        
        dfs(root, 0)
        return self.res
