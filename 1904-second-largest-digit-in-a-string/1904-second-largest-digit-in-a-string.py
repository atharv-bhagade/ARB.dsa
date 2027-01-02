class Solution:
    def secondHighest(self, s: str) -> int:
        no1 = -1 
        no2 = -1
        
        for i in s :
            if i.isdigit():
                t = int(i)
                if t > no1:
                    no2 = no1
                    no1 = t
                elif t > no2 and t != no1:
                    no2 = t
        return no2 

        