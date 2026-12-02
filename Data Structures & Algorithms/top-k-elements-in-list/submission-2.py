class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums) + 1)]
        count = {}
        for item in nums:
            count[item] = 1 + count.get(item, 0)
        
        for n, c in count.items():
            freq[c].append(n)        
        res = []
        for i in range(len(nums), -1, -1):
            for item in freq[i]:
                res.append(item)
                if len(res) == k:
                    return res
        