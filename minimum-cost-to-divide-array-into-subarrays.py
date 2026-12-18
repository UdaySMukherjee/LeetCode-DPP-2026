class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]
        kc = k * C[n]
        M = [0]
        B = [0]
        h = 0
        dp = 0
        for r in range(1, n + 1):
            x = P[r] + k
            while h + 1 < len(M) and M[h + 1] * x + B[h + 1] <= M[h] * x + B[h]:
                h += 1
            dp = M[h] * x + B[h] + P[r] * C[r] + kc
            m = -C[r]
            while len(M) - h >= 2 and (dp - B[-2]) * (M[-2] - M[-1]) <= (B[-1] - B[-2]) * (M[-2] - m):
                M.pop()
                B.pop()
            M.append(m)
            B.append(dp)
        return dp
