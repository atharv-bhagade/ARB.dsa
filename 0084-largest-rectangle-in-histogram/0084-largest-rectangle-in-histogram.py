class Solution:
    def largestRectangleArea(self, h: list[int]) -> int:
        pse = [0]*len(h)
        nse = [0]*len(h)
        stack = []
        pse[0] = -1
        nse[-1] = len(h)
        stack.append(0)
        for i in range(1,len(h)):
            while(stack and h[stack[-1]] >= h[i]):
                stack.pop()
            if (stack) : pse[i] = stack[-1]
            else:
                pse[i] = -1
            stack.append(i)

        stack.clear()
        stack.append(len(h)-1)
        for i in range(len(h)-2 , -1 ,-1):
            while(stack and h[stack[-1]] >= h[i]):
                stack.pop()
            if stack : nse[i] = stack[-1]
            else:
                nse[i] = len(h)
            stack.append(i)
        total = 0

        for i in range(len(h)):
            total = max(total , h[i] * (nse[i] - pse[i] -1) ) 
        return total

        