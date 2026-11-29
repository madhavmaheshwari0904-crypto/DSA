class Solution(object):
    def sumOfDistancesInTree(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        """adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        print(adj)
        ans=[]
        for i in range(n):
            dist=[-1]*(n+1)
            vis=[False]*(n+1)
            dist[i]=0
            l=deque([i])
            while l:
                u=l.popleft()
                if u==n:
                    break
                for v in adj[u]:
                    if dist[v]==-1:
                        dist[v]=dist[u]+1
                        l.append(v)
            ans.append(sum(dist)+1)
        return ans"""
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        parent = [-1] * n
        depth = [0] * n
        visited = [False] * n
        visited[0] = True
        order = []

        # 1. Single BFS from node 0
        q = deque([0])
        while q:
            u = q.popleft()
            order.append(u)
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    parent[v] = u
                    depth[v] = depth[u] + 1
                    q.append(v)
        count = [1] * n
        for u in reversed(order):
            if parent[u] != -1:
                count[parent[u]] += count[u]
        res = [0] * n
        res[0] = sum(depth)
        for u in order:
            for v in adj[u]:
                if v != parent[u]:
                    res[v] = res[u] - count[v] + (n - count[v])

        return res