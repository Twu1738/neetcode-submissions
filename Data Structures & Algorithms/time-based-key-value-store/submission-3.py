class TimeMap:

    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map.setdefault(key, []).append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if not self.map or key not in self.map.keys():
            return ""

        temp = self.map[key] 

        left = 0
        right = len(temp) - 1
        
        while left <= right:
            middle = (left + right) // 2

            if temp[middle][1] == timestamp:
                return temp[middle][0]

            if temp[middle][1] < timestamp:
                left = middle + 1
            else:
                right = middle - 1

        if temp[right][1] <= timestamp:
            return temp[right][0]
        else:
            return ""
