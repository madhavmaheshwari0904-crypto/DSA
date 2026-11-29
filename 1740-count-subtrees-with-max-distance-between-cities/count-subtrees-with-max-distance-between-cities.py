from collections import deque
class Solution(object):
    def countSubgraphsForEachDiameter(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        adj_list=[[]for _ in range(n)]
        for a,b in edges:
            adj_list[a-1].append(b-1)
            adj_list[b-1].append(a-1)
        print(adj_list)
        dist=[[-1]*(n) for _ in range(n)]
        for i in range(n):
            visted=[False]*n
            q=deque([i])
            visted[i]=True
            dist[i][i]=0
            while q:
                u=q.popleft()
                for v in adj_list[u]:
                    if dist[i][v]==-1:
                        dist[i][v]=dist[i][u]+1
                        q.append(v)
        ans=[0]*(n+1)
        def backtrack(idx, nodes, subset):
            if idx == n:
                k = len(nodes)
                if k < 2:
                    return
                edge_count = 0
                for u, v in edges:
                    if (u - 1) in subset and (v - 1) in subset:
                        edge_count += 1

                if edge_count == k - 1:
                    max_d = 0
                    for i in range(k):
                        for j in range(i + 1, k):
                            max_d = max(max_d, dist[nodes[i]][nodes[j]])
                    ans[max_d - 1] += 1
                return
            backtrack(idx + 1, nodes, subset)
            nodes.append(idx)
            subset.add(idx)
            backtrack(idx + 1, nodes, subset)
            nodes.pop()
            subset.remove(idx)

        backtrack(0, [], set())
        return ans[:len(edges)]
