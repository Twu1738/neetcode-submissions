class TimeMap:

    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key] = self.map.get(key, []) + [(value, timestamp)]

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

        for i in range(len(temp) - 1, -1, -1):
            if temp[i][1] < timestamp:
                return temp[i][0]
        return ""
