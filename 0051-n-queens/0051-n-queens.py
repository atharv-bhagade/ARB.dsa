class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        x = [0]*10
        
        answer = []
        def issafe( q,i):
            for j in range(1,q):
                if (x[j] == i or (abs(x[j]-i) == abs(j-q))):
                    return False
            return True
        
        def printer():
            z = []
            for i in range(1,n+1):
                o = ""
                for j in range(1,n+1):
                    if j == x[i]:
                        o += "Q"
                    else:
                        o += "."
                z.append(o)
            answer.append(z)





        def Nqueen(q):
            if (q > n):
                printer()
                return 
            for i in range(1,n+1):
                if issafe(q,i):
                    x[q] = i
                    Nqueen(q+1)
            
        Nqueen(1)
        return answer
                    
        