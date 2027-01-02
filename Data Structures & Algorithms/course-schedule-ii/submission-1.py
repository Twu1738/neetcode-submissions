class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preMap = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        # a course has 3 possible states:
        # finished    -> in done, already added to res
        # in progress -> in cycle, not added to res yet
        # not started -> not in done or cycle
        cycle = set()
        done = set()
        res = []

        # returns True if crs can be finished
        def dfs(crs):
            if crs in cycle:
                return False
            if crs in done:
                return True

            cycle.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            cycle.remove(crs)

            done.add(crs)
            res.append(crs)
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return []

        return res