class Solution:
    def findKthBit(self, n: int, k: int) -> str:
        dp = [0]
        i  = 0
        while(n > i):
            x = len(dp)
            dp.append(1)
            while(x > 0):
                dp.append(1^dp[x-1])
                x -= 1
            i += 1
        return str(dp[k-1])
        

        