class Solution:
    def merge(self, nums: list[list[int]]) -> list[list[int]]:
        nums.sort()
        ans = []
        for start, end in nums:

            if len(ans) == 0 or start > ans[-1][1]:
                ans.append([start, end])

            else:
                ans[-1][1] = max(ans[-1][1], end)

        return ans