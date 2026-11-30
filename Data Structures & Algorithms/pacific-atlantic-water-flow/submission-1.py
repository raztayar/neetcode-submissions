class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        A_visited = set()
        P_visited = set()
        m = len(heights)
        n = len(heights[0])
        dirs = ((0,1), (1,0), (0,-1), (-1,0))

        def bfs(i, j, visited):
            Q = deque([(i, j)])
            
            while Q:
                r, c = Q.popleft()

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    if nr in range(m) and nc in range(n) and (nr, nc) not in visited and heights[nr][nc] >= heights[r][c]:
                        visited.add((nr, nc))
                        Q.append((nr, nc))

        for j in range(n):
            if (0, j) not in P_visited:
                P_visited.add((0, j))
                bfs(0, j, P_visited)
            
            if (m-1, j) not in A_visited:
                A_visited.add((m-1, j))
                bfs(m-1, j, A_visited)

        for i in range(m):
            if (i, 0) not in P_visited:
                P_visited.add((i, 0))
                bfs(i, 0, P_visited)
            
            if (i, n-1) not in A_visited:
                A_visited.add((i, n-1))
                bfs(i, n-1, A_visited)
        
        return [list(p) for p in set.intersection(P_visited, A_visited)]

            

            
