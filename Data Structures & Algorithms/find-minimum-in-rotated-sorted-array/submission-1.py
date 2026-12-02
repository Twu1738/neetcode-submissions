class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        res = max(nums)
        while left <= right:
            middle = (left + right) // 2
            if nums[middle] < nums[right]:
                right = middle - 1
            else:
                left = middle + 1

            if nums[middle] < res:
                res = nums[middle]
        
        return res