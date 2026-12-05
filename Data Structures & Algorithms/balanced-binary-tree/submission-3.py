class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balanced = True
        if not root:
            return self.balanced

        def dfs(root):
            if not root:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)

            if abs(dfs(root.left) - dfs(root.right)) > 1:
                self.balanced = False

            return 1 + max(left, right)
        
        dfs(root)

        return self.balanced