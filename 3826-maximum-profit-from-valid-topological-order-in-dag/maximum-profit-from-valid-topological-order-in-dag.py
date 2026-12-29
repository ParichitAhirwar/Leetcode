class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        N = 1 << n
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)
        dp = [-1] * N
        dp[0] = 0
        for mask in range(N):
            if dp[mask] == -1:
                continue
            pos = mask.bit_count() + 1
            for v in range(n):
                if mask & (1 << v):
                    continue
                if (prereq[v] & mask) != prereq[v]:
                    continue
                new_mask = mask | (1 << v)
                profit = dp[mask] + score[v] * pos
                dp[new_mask] = max(dp[new_mask], profit)
        return dp[N - 1]