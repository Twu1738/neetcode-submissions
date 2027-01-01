class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # map each course to a pre req list
        preMap = { i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        
        # all courses along the current dfs path
        visited = set()
        def dfs(crs):
            if crs in visited:
                return False
            if not preMap[crs]:
                return True
            
            visited.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            
            visited.remove(crs)
            preMap[crs] = []
            return True

        # reminder: courses are labelled as numbers 0-indexed
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True