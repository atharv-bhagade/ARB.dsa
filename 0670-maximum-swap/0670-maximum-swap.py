class Solution:
    def maximumSwap(self, num: int) -> int:
        digits = [int(d) for d in str(num)]
        x = sorted(digits,reverse = True)
        if x == digits:
            return num
        i = 0 
        while(digits[i] == x[i]):
            i += 1
        j = len(digits)-1
        while (digits[j] != x[i]):
            j -= 1
        digits[i],digits[j] = digits[j],digits[i]
        num = int("".join(map(str, digits)))
        return num


        