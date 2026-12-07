class Solution:
    def maxArea(self, nums: List[int]) -> int:
        i = 0 
        j = len(nums)-1
        curr = 0
        

        while (i != j):
            curr = max(curr,min(nums[i],nums[j]) * (j-i))
            if (nums[i] <= nums[j]):
                i += 1
            else :
                j -= 1
            
            
        return curr
        