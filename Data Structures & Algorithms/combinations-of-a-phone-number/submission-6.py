class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        # use hashmap to map digits to chars
        letters = {"2": ["a", "b", "c"], "3": ["d", "e", "f"], 
        "4": ["g", "h", "i"], "5": ["j", "k", "l"], 
        "6": ["m", "n", "o"], "7": ["p", "q", "r", "s"], 
        "8": ["t","u","v"], "9": ["w","x", "y", "z"]}
        
        if not digits:
            return []

        # use backtracking to make decision trees
        # cur = current combination
        # i = current digit
        def backtrack(cur, i):
            if i == len(digits):
                res.append(cur)
                return
            for item in letters[digits[i]]:
                backtrack(cur + item, i + 1)

        backtrack("", 0)
        return res    