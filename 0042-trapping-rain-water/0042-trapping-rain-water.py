class Solution:
    def trap(self, arr: List[int]) -> int:
        lm ,rm , total = 0,0,0
        l = 0
        r = len(arr)-1

        while (l < r):
            if (arr[l] < arr[r]):
                if (arr[l] < lm):
                    total +=  lm - arr[l]
                else:
                    lm = arr[l]
                l += 1
            
            else:
                if (arr[r] < rm):
                    total += rm - arr[r]
                else:
                    rm = arr[r]
                r -= 1
        return total