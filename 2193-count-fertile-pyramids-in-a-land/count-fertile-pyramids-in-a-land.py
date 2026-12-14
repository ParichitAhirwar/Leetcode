class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(inverse):
            dp = [[0] * n for _ in range(m)]
            ans = 0

            rows = range(m - 1, -1, -1) if not inverse else range(m)

            for i in rows:
                for j in range(n):
                    if grid[i][j] == 0:
                        continue

                    if inverse:
                        if i == 0:
                            dp[i][j] = 1
                        else:
                            left = dp[i - 1][j - 1] if j > 0 else 0
                            mid = dp[i - 1][j]
                            right = dp[i - 1][j + 1] if j < n - 1 else 0

                            dp[i][j] = 1 + min(left, mid, right)
                    else:
                        if i == m - 1:
                            dp[i][j] = 1
                        else:
                            left = dp[i + 1][j - 1] if j > 0 else 0
                            mid = dp[i + 1][j]
                            right = dp[i + 1][j + 1] if j < n - 1 else 0

                            dp[i][j] = 1 + min(left, mid, right)

                    ans += dp[i][j] - 1

            return ans

        return count(False) + count(True)