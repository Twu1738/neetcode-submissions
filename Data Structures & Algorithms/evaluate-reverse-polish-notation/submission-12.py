class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = []
        ops = {
        "+" : lambda n1, n2: n2 + n1, 
        "-": lambda n1, n2 : n2 - n1, 
        "*": lambda n1, n2 : n2 * n1, 
        "/": lambda n1, n2 : n2 / n1
        }
        for item in tokens:
            if item not in ops:
                res.append(int(item))
                continue
            if len(res) >= 2 and item in ops:
                n1 = res.pop()
                n2 = res.pop()
                res.append(int(ops[item](n1, n2)))
            
        return int(res.pop())

        