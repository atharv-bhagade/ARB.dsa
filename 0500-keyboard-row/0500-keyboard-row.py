class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        set1 = set("qwertyuiop")
        set2 = set("asdfghjkl")
        set3 = set("zxcvbnm")
        answer = []

        for i in words:
            x = set(i.lower())
            if (x.issubset(set1) or x.issubset(set2) or x.issubset(set3)):
                answer.append(i)
        return answer


        
        