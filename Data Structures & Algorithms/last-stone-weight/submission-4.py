import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-stone for stone in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            y = heapq.heappop(stones)
            x = heapq.heappop(stones)

            # keeps the stones as their negative counterparts
            # so if y = -10, x = -6, y < x
            if y < x:
                y -= x
                heapq.heappush(stones, y)
            
        return -(stones[0]) if stones else 0
