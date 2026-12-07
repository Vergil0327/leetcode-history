"""
### Problem Breakdown & Algorithm Explanation

Each permutation of `[0, n - 1]` is a state, and reversing a prefix of length 
`pre[i]` transitions to a neighboring permutation at positive edge cost `cost[i]`.
Because edge weights are positive and non-uniform (`1 <= cost[i] <= 10^5`), 
**Dijkstra's algorithm** finds the minimum cost to reach the sorted target state 
`[0, 1, ..., n - 1]`.

---

### Core Idea: Shortest Path Over Permutations (Dijkstra)

1. State Space Size:
   - Since `n <= 8`, there are at most `8! = 40,320` distinct permutations.
   - Each state has at most `n <= 8` outgoing transitions (one per `(pre[i], cost[i])`).

2. State Representation & Transitions:
   - Represent a permutation as a tuple (or packed integer) so it is hashable and 
     immutable.
   - If `start == target`, return `0` immediately.
   - Push `(0, start)` onto a min-heap `pq` and set `dist[start] = 0`.
   - At each step, pop `(d, cur)`:
     - Skip stale entries if `d > dist.get(cur, INF)`.
     - If `cur == target`, return `d` (guaranteed optimal by Dijkstra).
     - For each `(p_len, c_val)` in `zip(pre, cost)`:
       - Form `nxt = cur[:p_len][::-1] + cur[p_len:]`.
       - If `d + c_val < dist.get(nxt, INF)`, update `dist[nxt] = d + c_val` and 
         push `(d + c_val, nxt)` to `pq`.
   - If the heap empties without reaching `target`, return `-1`.
"""
import heapq


class Solution:
    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
        start = tuple(nums)
        target = tuple(range(len(nums)))
        if start == target: return 0

        ops = list(zip(pre, cost))
        dist: dict[tuple[int, ...], int] = {start: 0}
        pq: list[tuple[int, tuple[int, ...]]] = [(0, start)]

        while pq:
            d, cur = heapq.heappop(pq)
            if d > dist.get(cur, float("inf")):
                continue
            if cur == target:
                return d

            for p_len, c_val in ops:
                nxt = cur[:p_len][::-1] + cur[p_len:]
                nd = d + c_val
                if nd < dist.get(nxt, float("inf")):
                    dist[nxt] = nd
                    heapq.heappush(pq, (nd, nxt))

        return -1