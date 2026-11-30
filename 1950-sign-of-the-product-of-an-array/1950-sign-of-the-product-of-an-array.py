class Solution:
    def arraySign(self, nums: list[int]) -> int:
        def signFunc(x):
            if 0 in x :
                return 0 
            answer = 1
            for i in x: 
                answer *= i
            if (answer > 0):
                return 1
            return -1
        return signFunc(nums)

        