class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            potential = target - nums[i]
            if potential not in seen.keys():
                seen[nums[i]] = i
            else:
                return [seen[potential], i]
        

