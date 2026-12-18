class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        m = n - 1
        d = list(map(sub, nums[1:], nums))
        starts = [0, *compress(range(1, m), map(ne, d[1:], d))]
        runs = len(starts)
        lens = list(map(sub, starts[1:] + [m], starts))
        vals = list(map(d.__getitem__, starts))
        best = min(n, max(lens) + 2)
        for j in range(runs - 1):
            s = vals[j] + vals[j + 1]
            if s & 1:
                continue
            D = s >> 1
            total = 3
            if lens[j] == 1 and j and vals[j - 1] == D:
                total += lens[j - 1]
            if lens[j + 1] == 1 and j + 2 < runs and vals[j + 2] == D:
                total += lens[j + 2]
            if total > best:
                best = total
        return best