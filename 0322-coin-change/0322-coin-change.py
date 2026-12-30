class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount < 1 :
            return 0
        cdp = [10000000]*(amount+1)
        cdp[0] = 0

        for i in range(1,amount+1):
            for j in coins:
                if (j <= i and cdp[i-j] != 10000000):
                    cdp[i] = min(cdp[i] , 1 + cdp[i-j])
        if cdp[amount] == 10000000:
            return -1
        return cdp[amount] 

        