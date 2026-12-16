import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []
        for x, y in points:
            dist = -(x ** 2 + y ** 2)        # negate → max-heap by distance
            heapq.heappush(maxHeap, (dist, x, y))
            if len(maxHeap) > k:
                heapq.heappop(maxHeap)       # kick out the farthest point

        return [[x, y] for _, x, y in maxHeap]