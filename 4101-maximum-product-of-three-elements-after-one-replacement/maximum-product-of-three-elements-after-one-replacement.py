class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        num1, num2 = -1, -1
        for n in nums:
            if n < 0:
                n *= -1
            if num1 < n:
                num2, num1 = num1, n
            elif num2 < n:
                num2 = n
        return num1 * num2 * 10**5