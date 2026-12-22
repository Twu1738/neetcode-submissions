class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []
        comb = []

        def dfs(cur, i):
            if cur == target:
                res.append(comb.copy())
                return
            if i >= len(nums) or cur + nums[i] > target:
                return      # sorted: if nums[i] is too big, everything after it is too

            # include current number
            comb.append(nums[i])
            dfs(cur + nums[i], i)

            # never include this number
            comb.pop()
            dfs(cur, i + 1)

        dfs(0, 0)
        return res