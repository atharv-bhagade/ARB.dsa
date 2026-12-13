class Solution:
    def replaceDigits(self, s: str) -> str:
        x = list(s)
        for i in range(0 ,len(x)):
            if ord(x[i]) >= 48 and ord(x[i])<= 57:
                x[i] = chr(ord(x[i-1])+int(x[i]))
        return "".join(x)