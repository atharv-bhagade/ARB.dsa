class Solution:

    def solve(self, s):

        ans = []

        for i in range(len(s)):

            ch = s[i]

            if ch in "+-*":

                left = self.solve(s[:i])
                right = self.solve(s[i + 1:])

                for x in left:

                    for y in right:

                        if ch == '+':
                            ans.append(x + y)
                        elif ch == '-':
                            ans.append(x - y)
                        else:
                            ans.append(x * y)

        if not ans:
            ans.append(int(s))

        return ans

    def diffWaysToCompute(self, s):
        return self.solve(s)