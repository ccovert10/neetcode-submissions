class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]:
            return None
        rows = len(grid)
        cols = len(grid[0])
        INF = 2147483647
        q = collections.deque()

        # 1. Seed the queue with all treasure chests (multi-source starting points)
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r, c))

        # 2. Expand outward wave by wave
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (
                    nr < 0
                    or nc < 0
                    or nr >= rows
                    or nc >= cols
                    or grid[nr][nc] != INF
                ):
                    continue
                grid[nr][nc] = grid[r][c] + 1
                q.append((nr, nc))