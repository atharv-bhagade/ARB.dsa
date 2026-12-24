class Solution:
    def lexicalOrder(self, n: int) -> list[int]:
        answer = []
        def adder(i):
            if i > n :
                return 
            answer.append(i)
            for j in range(10):
                num = i * 10 + j

                if (num > n):
                    break
                adder(num)

        for i in range(1, 10):
            if i > n:
                break
            adder(i)
        return answer