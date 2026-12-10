class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        freq = {}

        for word in s1.split() + s2.split():
            freq[word] = freq.get(word, 0) + 1
        answer = []
        for word in freq:
            if freq[word] == 1:
                answer.append(word)

        return answer