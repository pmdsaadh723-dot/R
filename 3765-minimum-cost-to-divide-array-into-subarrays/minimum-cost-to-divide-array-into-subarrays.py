class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        l = len(nums)
        pf1 = nums.copy()
        pf2 = cost.copy()
        for i in range(1, l):
            pf1[i] += pf1[i - 1]
            pf2[i] += pf2[i - 1]
        dp = [0] * (l + 1)
        for i in range(l - 1, -1, -1):
            mn = math.inf
            for j in range(i, l):
                sm = pf1[j] + k
                sm2 = pf2[j] - (pf2[i - 1] if i - 1 >= 0 else 0)
                nxt = dp[j + 1] + k * (pf2[-1] - (pf2[j]))
                mn = min(mn, (sm * sm2) + nxt)
            dp[i] = mn
        return dp[0]