class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        records = {}
        count = 0
        for i in s:
            if i not in records:
                records[i] = 1
                count += 1
            else:
                records[i] += 1
        ans = list(sorted(records.items(), key=lambda x: x[1]))
        i = 0
        answer = 0
        while (count > k):
            answer += ans[i][1]
            count -= 1
            i += 1
        return answer


        


        