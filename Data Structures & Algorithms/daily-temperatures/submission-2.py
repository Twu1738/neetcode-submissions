class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0] * len(temperatures)
        stack = []
        for i in range(len(temperatures)):
            if not stack:
                stack.append([temperatures[i], i])
            
            while stack and temperatures[i] > stack[-1][0]:
                temp = stack.pop()
                answer[temp[1]] = i - temp[1]
            stack.append([temperatures[i], i])
        return answer