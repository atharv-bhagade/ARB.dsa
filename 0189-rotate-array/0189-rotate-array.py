class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k = k % len(nums)
        x = []
        for i in nums[-k::]:
            x.append(i)
        y = x + nums[0:len(nums)-k]
        for i in range(0,len(nums)):
            nums[i] = y[i]