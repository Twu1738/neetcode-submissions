class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        comb = []

        def dfs(cur, i):
            if cur == target and comb not in res:
                res.append(comb.copy())
                return
            if i >= len(candidates) or cur + candidates[i] > target:
                return
            
            comb.append(candidates[i])
            dfs(cur + candidates[i], i + 1)
            
            temp = comb.pop()
            nexte = i
            while nexte < len(candidates) and candidates[nexte] == temp:
                nexte += 1
            dfs(cur, nexte)
        
        dfs(0, 0)
        return res