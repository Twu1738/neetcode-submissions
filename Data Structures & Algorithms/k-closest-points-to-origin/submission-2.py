import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        for item in points:
            distance = ((0 - item[0]) ** 2 + (0 - item[1]) ** 2) ** 0.5
            distances.append((distance, item[0], item[1]))

        heapq.heapify(distances)

        res = []
        while len(res) < k:
            minD = heapq.heappop(distances)
            res.append(minD[1:])
        
        return res
