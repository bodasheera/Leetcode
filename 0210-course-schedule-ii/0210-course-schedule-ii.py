class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        

        # normal topological sort using bfs

        # first make adjacency list
        adj = { node: [] for node in range(numCourses) }
        for nbr, node in prerequisites:
            adj[node].append(nbr)

        print(adj)
        # in degree
        indegree = { node: 0 for node in adj }
        for node in adj:
            for nbr in adj[node]:
                indegree[nbr] += 1

        print(indegree)

        # all the nodes with zero preq will be added first
        q = deque()
        for node in adj:
            if indegree[node] == 0:
                q.append(node)


        result = []

        while q:

            node = q.popleft()
            result.append(node)

            for nbr in adj[node]:

                indegree[nbr] -= 1
                if indegree[nbr] == 0:
                    q.append(nbr)


        # cycle detection
        for node in adj:
            if indegree[node] != 0:
                return []

        return result