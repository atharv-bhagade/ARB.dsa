class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xorr = 0
        for i in nums:
            xorr = xorr ^ i
        b1 = 0
        b2 = 0
        xorr = (xorr ^ (xorr - 1))& xorr
        for i in nums:
            if (i & xorr):
                b1 = b1^i
            else:
                b2 = b2 ^ i
        return [b1,b2]
        