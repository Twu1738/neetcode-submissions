class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        minSpeed = right
        while left <= right:
            time = 0
            middle = (right + left) // 2 
            for item in piles:
                time += -(-item // middle)
                if time > h:
                    break
            if time <= h:
                right = middle - 1
                minSpeed = min(middle, minSpeed)
            else:
                left = middle + 1

        return minSpeed
