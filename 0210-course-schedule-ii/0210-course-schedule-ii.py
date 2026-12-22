
from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        adjlist = [[] for i in range(numCourses)]

        for a, b in prerequisites:
            adjlist[b].append(a)

        indegree = [0] * numCourses

        for node in adjlist:
            for n in node:
                indegree[n] += 1

        queue = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        ans = []

        while queue:
            cur = queue.popleft()
            ans.append(cur)

            for node in adjlist[cur]:
                indegree[node] -= 1

                if indegree[node] == 0:
                    queue.append(node)

        if len(ans) == numCourses:
            return ans

        return []
