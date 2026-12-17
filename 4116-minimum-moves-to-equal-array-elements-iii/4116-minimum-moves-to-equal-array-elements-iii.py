class Solution:
    def minMoves(self, nums: List[int]) -> int:
        i = max(nums)
        count = 0
        for j in nums:
            count += i - j 
        return count

        