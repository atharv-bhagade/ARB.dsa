class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ms = []
        answer = {}
        for i in nums2[::-1]:
            while (ms and i > ms[-1]):
                ms.pop()
            if len(ms) == 0:
                answer[i] = -1
            else:
                answer[i] = ms[-1]
            ms.append(i)
        ans = []
        for i in nums1:
            ans.append(answer[i])
        return ans
        