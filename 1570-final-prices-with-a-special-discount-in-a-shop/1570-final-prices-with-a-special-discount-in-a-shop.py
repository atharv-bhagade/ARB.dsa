class Solution:
    def finalPrices(self, x : list[int]) -> list[int]:
        nse = [0]*len(x)
        stack = [0]*len(x)
        stack[-1] = x[-1]
        nse[-1] = x[-1]

        for i in range(len(x)-2 , -1 ,-1):
            while (stack and stack[-1] > x[i]):
                stack.pop()
            if stack:
                nse[i] = x[i] - stack[-1]
            else:
                nse[i] = x[i]
            stack.append(x[i])
        return nse
        