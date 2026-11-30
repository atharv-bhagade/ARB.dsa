class Solution:
    def threeSum(self, num: list[int]) -> list[list[int]]:
        ans = []
        num.sort()
        n = len(num)

        for i in range(n):

            if i > 0 and num[i] == num[i - 1]:
                continue

            j = i + 1
            k = n - 1

            while j < k:
                total = num[i] + num[j] + num[k]

                if total < 0:
                    j += 1
                elif total > 0:
                    k -= 1
                else:
                    ans.append([num[i], num[j], num[k]])
                    j += 1
                    k -= 1

                    while j < k and num[j] == num[j - 1]:
                        j += 1
                    while j < k and num[k] == num[k + 1]:
                        k -= 1

        return ans
        