class Solution:
    def getMaximumGold(self, grid: list[list[int]]) -> int:
        dirs = (
            (1,0),
            (0,1),
            (-1,0),
            (0,-1)
        )
        m, n = len(grid), len(grid[0])
        res = 0
        def dfs(r, c, seen):
            if (
                r < 0 or
                c < 0 or
                r == m or
                c == n or
                (r,c) in seen or
                grid[r][c] == 0
            ):
                return 0
            
            gold = grid[r][c]
            seen.add((r,c))

            for dx, dy in dirs:
                gold = max(gold, grid[r][c] + dfs(r+dx, c+dy, seen))
            
            # You want to backtrack so you can use this in
            # other paths up the stack
            seen.remove((r,c))

            return gold
        
        for r in range(m):
            for c in range(n):
                seen = set()
                res = max(dfs(r, c, seen), res)
        return res