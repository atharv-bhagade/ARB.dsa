class Solution:
    def dailyTemperatures(self, t: list[int]) -> list[int]:
        nge = [0]*len(t)
        stack = []
        nge[-1] = 0
        stack.append(len(t)-1)
        for i in range(len(t)-2 , -1 , -1):
            while(stack and t[stack[-1]] <= t[i]):
                stack.pop()

            if (stack):
                nge[i] = stack[-1] - i
            else:
                nge[i] = 0
            stack.append(i)
        return nge       