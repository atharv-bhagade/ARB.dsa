class Solution:
    def grayCode(self, n: int) -> list[int]:
        answer = [0]
        i = 1
        while (len(answer)<(1<<n)):
            x = len(answer)
        
            for j in range(x-1,-1,-1):
                answer.append(answer[j]^i)
            i = i<<1
        return answer
        