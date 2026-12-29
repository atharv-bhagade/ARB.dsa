class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
    
        intervals.append(newInterval)
        intervals.sort()
        ans = []
        for start, end in intervals:

            if len(ans) == 0 or start > ans[-1][1]:
                ans.append([start, end])

            else:
                ans[-1][1] = max(ans[-1][1], end)

        return ans
        
                
            
            
            

        
        