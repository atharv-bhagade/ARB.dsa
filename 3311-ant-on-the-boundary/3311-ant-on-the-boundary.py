class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        sumi = 0
        count = 0
        for i in nums:
            sumi += i
            if sumi == 0:
                count += 1
        return count 
        