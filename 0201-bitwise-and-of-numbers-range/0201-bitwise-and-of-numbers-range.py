class Solution:
    def rangeBitwiseAnd(self, L: int, R: int) -> int:
        s = 0
        while (L != R):
            L = L>>1
            R = R>>1
            s += 1
        return L<<s            
       
        