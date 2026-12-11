# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = root.val

        def dfs(node):
            if not node:
                return 0

            # left and right sub tree res
            leftGain = dfs(node.left)
            rightGain = dfs(node.right)

            # best path that bends at this node
            bentPath = node.val
            if leftGain > 0:
                bentPath += leftGain
            if rightGain > 0:
                bentPath += rightGain

            # checks if the bend at this node gives us
            # the best result compared to other nodes
            self.res = max(self.res, bentPath)

            # best single-side path to hand up to the parent
            if leftGain > 0 or rightGain > 0:
                return node.val + max(leftGain, rightGain)
            return node.val

        dfs(root)
        return self.res
