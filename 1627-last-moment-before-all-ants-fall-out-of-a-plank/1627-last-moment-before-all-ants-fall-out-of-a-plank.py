class Solution:
    def getLastMoment(self, n: int, left: list[int], right: list[int]) -> int:

        maxi = -1
        for i in left:
            maxi = max(maxi,i)
        for i in right:
            maxi = max(maxi,n-i)
        return maxi
    
    
        