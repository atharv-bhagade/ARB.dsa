
class Solution:
    def wiggleMaxLength(self, nums: list[int]) -> int:
        if not nums:
            return 0

        cl = 1
        prev_diff = 0

        for i in range(1, len(nums)):
            curr_diff = nums[i] - nums[i - 1]

            if (curr_diff > 0 and prev_diff <= 0) or (curr_diff < 0 and prev_diff >= 0):

                cl += 1
                prev_diff = curr_diff

        return cl
