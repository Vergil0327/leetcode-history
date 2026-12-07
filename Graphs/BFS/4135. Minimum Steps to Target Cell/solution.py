"""
### Problem Breakdown & Algorithm Explanation

Every valid entry into the grid costs `1` step, and every move between two 
adjacent open cells also costs `1` step. Because all edge/entry weights are equal 
to `1`, **Breadth-First Search (BFS)** finds the minimum total steps to reach 
`(tr, tc)`.

---

### Core Idea: Multi-Source BFS from Valid Entry Cells

1. Direction Bitmasks:
   - `1` (`0001`): Up -> `(-1, 0)`
   - `2` (`0010`): Right -> `(0, +1)`
   - `4` (`0100`): Down -> `(+1, 0)`
   - `8` (`1000`): Left -> `(0, -1)`

2. Entry Points (Distance = 1):
   A cell `(r, c)` can be entered from outside the grid in `1` step if it lies 
   on a boundary and has the outward-pointing bit set:
   - Top edge (`r == 0`) with bit `1` (Up)
   - Bottom edge (`r == m - 1`) with bit `4` (Down)
   - Left edge (`c == 0`) with bit `8` (Left)
   - Right edge (`c == n - 1`) with bit `2` (Right)
   *(Note: A corner cell with two outward open bits—such as `r == 0` and `c == 0` 
   with both Up and Left open—still costs `1` step to enter, so we initialize 
   `dist[r][c] = 1` and push `(r, c)` to the queue once.)*

3. BFS Traversal:
   - Pop `(r, c)` with current step count `d = dist[r][c]`.
   - If `(r, c) == (tr, tc)`, return `d`.
   - For each direction `(bit, dr, dc)`, if `grid[r][c] & bit` is non-zero, check 
     neighbor `(nr, nc) = (r + dr, c + dc)`. Since shared sides are consistent, 
     an open side in `(r, c)` allows moving into `(nr, nc)` if in bounds and 
     unvisited (`dist[nr][nc] == -1`), setting `dist[nr][nc] = d + 1`.
   - If the queue empties without reaching `(tr, tc)`, return `-1`.
"""
from collections import deque


class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m = len(grid)
        n = len(grid[0])
        tr, tc = target

        UP, RIGHT, DOWN, LEFT = 1, 2, 4, 8
        dist = [[-1] * n for _ in range(m)]
        q: deque[tuple[int, int]] = deque()

        for r in range(m):
            for c in range(n):
                mask = grid[r][c]
                can_enter = (
                    (r == 0 and (mask & UP))
                    or (r == m - 1 and (mask & DOWN))
                    or (c == 0 and (mask & LEFT))
                    or (c == n - 1 and (mask & RIGHT))
                )
                if can_enter:
                    dist[r][c] = 1
                    q.append((r, c))

        if dist[tr][tc] != -1: return dist[tr][tc]

        directions = (
            (UP, -1, 0),
            (RIGHT, 0, 1),
            (DOWN, 1, 0),
            (LEFT, 0, -1),
        )

        while q:
            r, c = q.popleft()
            d = dist[r][c]
            mask = grid[r][c]

            for bit, dr, dc in directions:
                if mask & bit:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and dist[nr][nc] == -1:
                        if nr == tr and nc == tc:
                            return d + 1
                        dist[nr][nc] = d + 1
                        q.append((nr, nc))

        return -1