class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        P = [0] * (n + 1)
        S = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            S[i + 1] = S[i] + cost[i]

        INF = 10**30

        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):
            curr = [INF] * (n + 1)
            hull = deque()

            for i in range(t, n + 1):
                j = i - 1

                # Add line: y = -S[j] * x + prev[j]
                if prev[j] != INF:
                    m = -S[j]
                    b = prev[j]

                    while len(hull) >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if (b2 - b1) * (m2 - m) >= \
                           (b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                x = P[i] + k * t

                # Query minimum
                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]

                    if m1 * x + b1 >= m2 * x + b2:
                        hull.popleft()
                    else:
                        break

                m, b = hull[0]

                curr[i] = (
                    P[i] * S[i]
                    + k * t * S[i]
                    + m * x + b
                )

            # Important: consider every possible partition count
            ans = min(ans, curr[n])
            prev = curr

        return ans