class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 3:
            return n

        # Consecutive differences
        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]

        # Prefix lengths of equal differences
        left = [1] * (n - 1)
        for i in range(1, n - 1):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        # Suffix lengths of equal differences
        right = [1] * (n - 1)
        for i in range(n - 3, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(n, max(max(left), max(right)) + 1)

        for i in range(n):
            if i == 0:
                ans = max(ans, right[1] + 2)
                continue

            if i == n - 1:
                ans = max(ans, left[n - 3] + 2)
                continue

            # A replacement can extend either side independently.
            # Also check whether both sides can be joined.
            ans = max(ans, left[i - 1] + 2, right[i] + 2)

            d = nums[i + 1] - nums[i - 1]

            if d % 2 == 0:
                d //= 2

                l = left[i - 2] if i >= 2 and diff[i - 2] == d else 0
                r = right[i + 1] if i + 1 < n - 1 and diff[i + 1] == d else 0

                ans = max(ans, l + r + 3)

        return min(ans, n)