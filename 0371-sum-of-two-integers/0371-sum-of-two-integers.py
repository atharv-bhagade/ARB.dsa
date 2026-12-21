
class Solution:
    def getSum(self, a: int, b: int) -> int:

        mask = 0xffffffff
        while b != 0:
            total = (a ^ b) & mask
            carry = ((a & b) << 1) & mask

            a = total
            b = carry

        if a > 0x7fffffff:
            a = ~(a ^ mask)

        return a
