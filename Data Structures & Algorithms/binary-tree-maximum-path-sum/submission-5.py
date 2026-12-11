class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node:
                return 0, float("-inf")

            leftGain, leftBest = dfs(node.left)
            rightGain, rightBest = dfs(node.right)

            leftGain = max(leftGain, 0)
            rightGain = max(rightGain, 0)

            bentPath = node.val + leftGain + rightGain
            best = max(bentPath, leftBest, rightBest)

            return node.val + max(leftGain, rightGain), best

        return dfs(root)[1]