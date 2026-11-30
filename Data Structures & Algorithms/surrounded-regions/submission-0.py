class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])
        outsiders = set()

        dirs = ((1,0), (0,1), (-1,0), (0,-1))

        def on_edge(i, j):
            return i in {0, m-1} or j in {0, n-1}
        
        Q = deque()
        
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O' and on_edge(i, j):
                    outsiders.add((i, j))
                    Q.append((i, j))
        
        while Q:
            r, c = Q.popleft()

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if nr in range(m) and nc in range(n) and (nr, nc) not in outsiders and board[nr][nc] == 'O':
                    outsiders.add((nr, nc))
                    Q.append((nr, nc))
        
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O' and (i, j) not in outsiders:
                    board[i][j] = 'X'

        
