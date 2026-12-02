class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top = 0
        bot = len(matrix) - 1

        while top <= bot:
            row = (top + bot) // 2
            if target > matrix[row][-1]:
                top = row + 1
            elif target < matrix[row][0]:
                bot = row - 1
            else:
                break
        if not (top <= bot):
            return False

        left = 0
        right = len(matrix[row]) - 1
        temp = matrix[row]
        while left <= right:
            middle = (left + right) // 2
            if temp[middle] == target:
                return True
            elif temp[middle] < target:
                left = middle + 1
            else:
                right = middle - 1

        return False