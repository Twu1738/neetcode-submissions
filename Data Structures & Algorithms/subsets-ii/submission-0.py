class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        def dfs(i, cur):
            if i == len(nums):
                print(cur)
                res.append(cur.copy())
                return
            
            cur.append(nums[i])
            dfs(i + 1, cur)

            while i < len(nums) and nums[i] == cur[-1]:
                i += 1
            
            cur.pop()
            dfs(i, cur)
            
        dfs(0, [])
        return res

