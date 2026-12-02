class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            potential = target - nums[i]
            if potential in seen.keys():
                return sorted([i, seen[potential]])
            seen[nums[i]] = i
 