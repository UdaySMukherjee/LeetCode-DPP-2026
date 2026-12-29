class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prerequisites = [0] * n

        for u, v in edges:
            prerequisites[v] |= 1 << u

        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == -1:
                continue

            position = mask.bit_count() + 1

            for node in range(n):
                bit = 1 << node

                if mask & bit:
                    continue

                if (mask & prerequisites[node]) != prerequisites[node]:
                    continue

                new_mask = mask | bit

                new_profit = dp[mask] + position * score[node]

                dp[new_mask] = max(dp[new_mask], new_profit)

        return dp[(1 << n) - 1]
