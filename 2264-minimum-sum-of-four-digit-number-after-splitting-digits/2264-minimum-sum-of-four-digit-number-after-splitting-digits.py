class Solution:
    def minimumSum(self, nums: int) -> int:
        answer = []
        for i in str(nums):
            answer.append(int(i))
        answer.sort()
        x = ((answer[1]*10)+answer[2])+((answer[0]*10)+answer[3])
        return x
        