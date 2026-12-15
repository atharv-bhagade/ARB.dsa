class Solution:
    def convert(self, s: str, numRows: int) -> str:
        answer = [[] for _ in range(numRows)]
        i = 0
        j = 0

        if numRows == 1:
            return s


        while i < len(s):
            while j < numRows and i < len(s):
                answer[j].append(s[i])
                j += 1
                i += 1
            j -= 2
            while j >= 0 and i < len(s):
                answer[j].append(s[i])
                j -= 1
                i += 1
            j = 1

        return "".join("".join(row) for row in answer)