class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        record ={}
        j = 0
        for i in nums:
            record[i] = j
            j += 1
        
            
        for i in operations:
            nums[record[ i[0] ] ] = i[1]
            record[(i[1])] = record[i[0]] 
        return nums