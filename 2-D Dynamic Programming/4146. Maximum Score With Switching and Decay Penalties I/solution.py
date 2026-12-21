"""
### Problem Breakdown & Algorithm Explanation

At each step `i`, we choose a state `s in {0, 1, 2}` and earn `events[i][s]`.
- At step `0`, there is no penalty (`streak = 1`, score = `events[0][s]`).
- For `i >= 1`:
  - Staying in `cur == prev` after a streak of `k` steps (`k` = how many
    consecutive steps `i - k .. i - 1` were in `cur`) pays `decay[cur] * k` and
    extends the streak to `k + 1`.
  - Switching from `prev != cur` pays `transitionCost[prev][cur]` and resets
    the streak to `1`.

---

### Core Idea: Rolling DP Over `(state, streak_length)`

Let `dp[s][k]` be the maximum score after the current step ending in state `s`
with consecutive run length `k` (`1 <= k <= i + 1`):
1. Precompute `best_prev[s] = max_{1 <= k <= i} dp[s][k]` for each state `s`.
2. For each `cur in {0, 1, 2}`:
   - **Stay:** for `k = 1 .. i`,
         `new_dp[cur][k + 1] = max(new_dp[cur][k + 1], dp[cur][k] + events[i][cur] - decay[cur] * k)`
   - **Switch:** for `prev != cur`,
         `new_dp[cur][1] = max(new_dp[cur][1], best_prev[prev] + events[i][cur] - transitionCost[prev][cur])`
3. After step `n - 1`, return the maximum over all `s in {0, 1, 2}` and `k in 1..n`.
"""
class Solution:
    def maxScore(
        self,
        events: list[list[int]],
        transitionCost: list[list[int]],
        decay: list[int],
    ) -> int:
        n = len(events)
        if n == 0: return 0

        NEG_INF = -10**30
        dp = [[NEG_INF] * (n + 1) for _ in range(3)]
        for s in range(3):
            dp[s][1] = events[0][s]

        for i in range(1, n):
            best_prev = [max(dp[s][1 : i + 1]) for s in range(3)]
            new_dp = [[NEG_INF] * (n + 1) for _ in range(3)]

            for cur in range(3):
                ev = events[i][cur]
                d_cur = decay[cur]

                # Stay in cur: streak k -> k + 1, penalty = decay[cur] * k
                for k in range(1, i + 1):
                    prev_val = dp[cur][k]
                    if prev_val > NEG_INF:
                        cand = prev_val + ev - d_cur * k
                        if cand > new_dp[cur][k + 1]:
                            new_dp[cur][k + 1] = cand

                # Switch from prev != cur: streak resets to 1
                for prev in range(3):
                    if prev == cur:
                        continue
                    prev_best = best_prev[prev]
                    if prev_best > NEG_INF:
                        cand = prev_best + ev - transitionCost[prev][cur]
                        if cand > new_dp[cur][1]:
                            new_dp[cur][1] = cand

            dp = new_dp

        ans = NEG_INF
        for s in range(3):
            for k in range(1, n + 1):
                if dp[s][k] > ans:
                    ans = dp[s][k]
        return ans