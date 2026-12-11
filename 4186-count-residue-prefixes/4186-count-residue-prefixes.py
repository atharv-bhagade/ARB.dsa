class Solution:
    def residuePrefixes(self, s: str) -> int:
        count = 0 
        y = set()
        for i in range(0,len(s)):
            y.add(s[i])
            if (len(y) == (i+1)%3):
                count += 1
            if (len(y) >= 3):
                break
            
        return count 
            

            
            
                    