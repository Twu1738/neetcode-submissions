class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        indices = [0]
        res = [0] * len(temperatures)
        for i in range(1, len(temperatures)):
            if temperatures[i] > temperatures[indices[-1]]:
                while len(indices) > 0 and temperatures[i] > temperatures[indices[-1]]:
                    current = indices.pop()
                    difference = i - current
                    res[current] = difference
                indices.append(i)
            else:
                indices.append(i)
        return res