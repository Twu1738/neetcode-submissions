import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        temp = {}
        for item in points:
            distance = ((0 - item[0]) ** 2 + (0 - item[1]) ** 2) ** 0.5
            temp[distance] = temp.get(distance, [])+ [item]
            distances.append(distance)

        heapq.heapify(distances)
        print(distances)
        print(temp)
        res = []
        while len(res) < k:
            minD = heapq.heappop(distances)
            res.append(temp[minD].pop())
        
        return res
