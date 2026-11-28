class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        freq, l = defaultdict(int), len(items)
        items.sort(key=lambda x:x[1])

        for i in range(l):
            f, p = items[i]
            for j in range(1, floor(f ** 0.5) + 1):
                if f % j == 0:
                    freq[j] += 1
                    if f // j != j:
                        freq[f // j] += 1
        cost = budget
        minprice = items[0][1]
        total = 0
        
        for i in range(l):
            f, p = items[i]
            g = freq[f] - 1
            if p > 2*minprice:
                break
            pick = min(g, cost // p)
            total += pick * 2
            cost -= pick * p
        total += floor(cost / minprice)
        return total