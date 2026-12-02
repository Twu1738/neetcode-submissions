class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = 0
        max = matrix[row][-1]
        while max < target:
            try:
                row += 1 
                max = matrix[row][-1]
            except IndexError:
                return False

        left = 0
        right = len(matrix[row]) - 1
        middle = (left + right) // 2
        temp = matrix[row]
        while left <= right:
            if temp[middle] == target:
                return True
            elif temp[middle] < target:
                left = middle + 1
            else:
                right = middle - 1
            middle = (left + right) // 2

        return False