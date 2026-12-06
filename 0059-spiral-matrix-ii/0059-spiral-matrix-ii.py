class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        answer = [[0] * n for _ in range(n)]
        top, bottom = 0, n - 1
        left, right = 0, n - 1
        val = 1

        while val <= n * n:
 
            for col in range(left, right + 1):
                answer[top][col] = val
                val += 1
            top += 1

            for row in range(top, bottom + 1):
                answer[row][right] = val
                val += 1
            right -= 1

            for col in range(right, left - 1, -1):
                answer[bottom][col] = val
                val += 1
            bottom -= 1

            for row in range(bottom, top - 1, -1):
                answer[row][left] = val
                val += 1
            left += 1

        return answer

        