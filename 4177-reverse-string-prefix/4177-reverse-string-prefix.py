class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        x = s[0:k]
        return x[::-1] + s[k:]
        