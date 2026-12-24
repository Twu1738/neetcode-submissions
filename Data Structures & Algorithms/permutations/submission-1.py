class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def dfs(cur, used):
            if len(cur) == len(nums):
                res.append(cur.copy())
                return

            for item in nums:
                if item not in used:
                    cur.append(item)
                    used.add(item)
                    dfs(cur, used)
                    cur.pop()
                    used.remove(item)

        dfs([], set())
        return res