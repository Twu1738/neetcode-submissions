class Solution:
    def maxArea(self, height: list[int]) -> int:
        start = 0
        end = len(height) - 1
        max_area = 0
        while start < end:
            max_area = max(min(height[start], height[end]) * (end - start), max_area)
            if height[start] < height[end]:
                start += 1
            else:
                end -= 1            
        return max_area