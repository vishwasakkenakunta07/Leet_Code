class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        graph = [[] for i in range(n)]
        for u,v in edges:
            graph[v].append(u)
            graph[u].append(v)
        visited = [False] * n
        q = []
        q.append(source)
        visited[source] = True
        while(len(q) > 0):
            a = q.pop()
            if a == destination:
                return True
            for ne in graph[a]:
                if not visited[ne]:
                    q.append(ne)
                visited[ne] = True
        return False
