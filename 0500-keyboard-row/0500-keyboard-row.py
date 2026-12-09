class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        set1 = set("qwertyuiop")
        set2 = set("asdfghjkl")
        set3 = set("zxcvbnm")
        answer = []

        for i in words:
            if (set(i.lower()).issubset(set1) or set(i.lower()).issubset(set2) or set(i.lower()).issubset(set3)):
                answer.append(i)
        return answer


        
        