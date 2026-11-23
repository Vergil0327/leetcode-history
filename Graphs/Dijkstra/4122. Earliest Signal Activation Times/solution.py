"""
### Problem Breakdown & Algorithm Explanation

We need to determine the earliest timestamp `ans[i]` at which each node `i` 
receives signals from at least `requiredSignals[i]` distinct incoming neighbors.

---

### Key Observations

1. Distinct Incoming Neighbors Guaranteed:
   - Each node activates at most once and transmits along each outgoing edge at most once.
   - The graph has no parallel directed edges (at most one edge `u -> v`).
   - Therefore, every signal arriving at node `v` automatically originates from a 
     distinct incoming neighbor. We only need to count how many signals reach `v`.

2. Event-Driven Simulation (Dijkstra-Style Min-Heap):
   - Because delays are positive (`delay_i >= 1`), signal arrival times are strictly 
     monotonically non-decreasing when processed via a min-heap ordered by arrival time `t`.
   - Initialize `ans = [-1] * n` and `ans[0] = 0`.
   - Push all outgoing edges `(d, v)` from node `0` into the min-heap `pq`.
   - Pop the earliest arrival event `(t, u)`:
     - If `u` is already active (`ans[u] != -1`), ignore the signal.
     - Otherwise, decrement `rem[u]` (remaining signals needed for node `u`).
     - When `rem[u]` reaches `0`, node `u` activates at time `t`:
       record `ans[u] = t` and push `(t + d, v)` for every outgoing edge `u -> v` 
       whose destination `v` is still inactive.
   - Once the min-heap empties, any node still having `ans[i] == -1` never activates.
"""
import heapq

class Solution:
    def earliestActivationTimes(
        self, n: int, edges: list[list[int]], requiredSignals: list[int]
    ) -> list[int]:
        graph = [[] for _ in range(n)]
        for u, v, d in edges:
            graph[u].append((v, d))
            
        ans = [-1] * n
        ans[0] = 0
        rem = requiredSignals[:]
        
        # Min-heap storing (arrival_time, node)
        pq = [(d, v) for v, d in graph[0]]
        heapq.heapify(pq)
        
        while pq:
            t, node = heapq.heappop(pq)
            
            # Ignore signals arriving after node u has already activated
            if ans[node] != -1:
                continue
                
            rem[node] -= 1
            if rem[node] == 0:
                ans[node] = t
                for v, d in graph[node]:
                    if ans[v] == -1:
                        heapq.heappush(pq, (t + d, v))
                        
        return ans