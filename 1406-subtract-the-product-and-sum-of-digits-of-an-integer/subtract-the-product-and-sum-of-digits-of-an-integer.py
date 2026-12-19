class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        sum = 0
        prod = 1
        temp = n
        while temp > 0:
            r = temp%10
            sum = sum + r
            prod = prod*r
            temp //= 10
        
        return prod - sum
