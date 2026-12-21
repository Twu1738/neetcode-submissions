import heapq

class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []


    def addNum(self, num: int) -> None:
        if not self.left or num <= -self.left[0]:
            heapq.heappush(self.left, -num)
        else:
            heapq.heappush(self.right, num)
        
        if len(self.left) >= len(self.right) + 2:
            temp = -(heapq.heappop(self.left))
            heapq.heappush(self.right, temp)
        if len(self.right) >= len(self.left) + 2:
            temp = -(heapq.heappop(self.right))
            heapq.heappush(self.left, temp)

    def findMedian(self) -> float:
        leftMax = 0
        rightMin = 0

        if self.left:
            leftMax = -self.left[0]
        if self.right:
            rightMin = self.right[0]

        if (len(self.left) + len(self.right)) % 2 == 1:
            if len(self.left) > len(self.right):
                return leftMax
            return rightMin
        return (leftMax + rightMin) / 2
            
        
        