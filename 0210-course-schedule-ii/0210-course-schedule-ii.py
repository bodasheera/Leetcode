class Solution:


    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        
        # normal topological sort using bfs

        # first make adjacency list
        adj = { node: [] for node in range(numCourses) }
        for nbr, node in prerequisites:
            adj[node].append(nbr)

        q = deque()
        visited = [ 0 for _ in range(numCourses)]
        path =  [ 0 for _ in range(numCourses)]


        def dfs(node):

            visited[node] = 1
            path[node] = 1

            # hypothesis
            for nbr in adj[node]:

                if path[nbr] == 1:
                    return True


                elif visited[nbr] == 0:
                    if dfs(nbr):
                        return True

            # induction - since parent will have zero preq now
            q.appendleft(node)

            path[node] = 0
            
            return False


        for node in adj:
            if visited[node] == 0:
                dfs(node)

        print(path)

        for flag in path:
            if flag != 0:
                return []


        return list(q)

       
    
    def findOrderBFS(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    
        # normal topological sort using bfs

        # first make adjacency list
        adj = { node: [] for node in range(numCourses) }
        for nbr, node in prerequisites:
            adj[node].append(nbr)

        # in degree
        indegree = { node: 0 for node in adj }
        for node in adj:
            for nbr in adj[node]:
                indegree[nbr] += 1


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