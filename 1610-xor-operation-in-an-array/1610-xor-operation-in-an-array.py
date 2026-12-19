class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        xor = 0
        while (n):
            xor = xor ^ start
            start += 2
            n -= 1
        return xor
