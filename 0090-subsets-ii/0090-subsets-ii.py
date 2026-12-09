class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        answer = [[]]
        for num in nums:
            demo = []
            for subset in answer:
                if (subset + [num]) not in answer:
                    demo.append(subset + [num])
            answer += demo
        return answer