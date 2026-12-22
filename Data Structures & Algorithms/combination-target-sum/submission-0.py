class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        comb = []

        def dfs(cur, i):
            if cur == target:
                res.append(comb.copy())
                return
            if cur > target or i >= len(nums):
                return

            comb.append(nums[i])
            dfs(cur + nums[i], i)

            comb.pop()
            dfs(cur, i + 1)
            

        dfs(0, 0)
        return res