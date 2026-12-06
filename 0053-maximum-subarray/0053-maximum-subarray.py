import math
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxi = -math.inf 
        sumi = 0
        for i in nums:
            if sumi < 0 :
                sumi = 0
            sumi += i
            if sumi > maxi :
                maxi = sumi

        return max(sumi,maxi)
            
        