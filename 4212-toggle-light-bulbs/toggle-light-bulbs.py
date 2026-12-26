class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        a=[]
        for i in bulbs:
            c=bulbs.count(i)
            if c%2!=0 and i not in a:
                a.append(i)
        return sorted(a)