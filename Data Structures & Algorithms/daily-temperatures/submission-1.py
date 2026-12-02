class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        indices = [0]
        res = [0] * len(temperatures)
        for i in range(1, len(temperatures)):
            while indices and temperatures[i] > temperatures[indices[-1]]:
                current = indices.pop()
                res[current] = i - current
            indices.append(i)
        return res