class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for i in s:
            if len(stack) != 0 and abs(ord(i) - ord(stack[len(stack) - 1]))%24 == 1 :
                stack.pop()
            else:
                stack.append(i)
        return "".join(stack)



        