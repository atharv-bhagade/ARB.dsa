class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        x = nums[0]*nums[1]
        y = nums[0]*nums[-1]
        z = nums[-2]*nums[-1]
        def multipler(x):
            if (x < 0):
                x *= (-100000)
            else:
                x*= (100000)
            return x

        x = multipler(x)
        y = multipler(y)
        z = multipler(z)

        return max(x,y,z)
        