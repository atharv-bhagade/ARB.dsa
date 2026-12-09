class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        x = len(nums)
        nums = nums+nums
        print(nums)
        answer = [0] * len(nums)
        ms = []
        j = len(nums)-1
        for i in nums[::-1]:
            while (ms and i >= ms[-1]):
                ms.pop()
            if len(ms) == 0:
                answer[j] = -1
            else:
                answer[j] = ms[-1]
            ms.append(i)
            j -= 1
        print(answer)
        return answer[0:x]
        