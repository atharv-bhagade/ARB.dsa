class Solution:
    def arraySign(self, nums: list[int]) -> int:
        def signFunc(x):
            answer = 1
            for i in x: 
                answer *= i
            if (answer >= 0):
                return min(1,answer)
            return -1
        return signFunc(nums)

        