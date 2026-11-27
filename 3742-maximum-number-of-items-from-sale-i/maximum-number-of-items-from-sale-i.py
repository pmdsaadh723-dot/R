class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        min_price = min(p for _, p in items)
        max_f = max(f for f, _ in items)
        freq = [0] * (max_f + 1)

        for f, _ in items:
            freq[f] += 1
        mult_count = [0] * (max_f + 1)

        for f in range(1, max_f + 1):
            if freq[f]:
                for m in range(f, max_f + 1, f):
                    mult_count[f] += freq[m]
        dp = [-1] * (budget + 1)
        dp[0] = 0

        for f, p in items:
            gain = mult_count[f]
            for c in range(budget, p - 1, -1):
                if dp[c - p] != -1 and dp[c - p] + gain > dp[c]:
                    dp[c] = dp[c - p] + gain

        ans = 0
        for c in range(budget + 1):
            if dp[c] != -1:
                ans = max(ans, dp[c] + (budget - c) // min_price)
        return ans