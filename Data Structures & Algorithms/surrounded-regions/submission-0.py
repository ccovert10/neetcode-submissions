class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return None
        rows = len(board)
        cols = len(board[0])
        
        def capture(r: int, c: int) -> None:
            if r < 0 or c < 0 or r == rows or c == cols or board[r][c] != "O":
                return
            board[r][c] = "T"
            capture(r + 1, c)
            capture(r - 1, c)
            capture(r, c + 1)
            capture(r, c - 1)

        # Phase 1: Mark all border-connected 'O' regions as 'T' (safe)
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O" and (r == 0 or r == rows - 1 or c == 0 or c == cols - 1):
                    capture(r, c)

        # Phase 2 & 3: Flip remaining 'O' -> 'X' (captured) and 'T' -> 'O' (restored)
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"
