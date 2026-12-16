import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums = [-num for num in nums]
        heapq.heapify(nums)

        count = 0
        while count < k:
            res = heapq.heappop(nums)
            count += 1
        
        return -res