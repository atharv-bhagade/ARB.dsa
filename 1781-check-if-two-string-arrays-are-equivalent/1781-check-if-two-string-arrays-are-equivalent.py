class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        s = ""
        t = ""
        for i in word1:
            s += i
        for j in word2:
            t += j
        return (s == t)
        