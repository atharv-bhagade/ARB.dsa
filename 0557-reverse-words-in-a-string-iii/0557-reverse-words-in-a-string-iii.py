class Solution:
    def reverseWords(self, s: str) -> str:
        t = ""
        answer = ""
        i = 0
        while (i < len(s)):

            t = ""
            while (i < len(s) and s[i] != " "):
                t += s[i]
                i += 1
            answer += t[::-1]
            answer += " "
            i += 1
        return answer[0:len(answer)-1]

        