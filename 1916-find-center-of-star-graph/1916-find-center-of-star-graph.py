class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        x = edges[0][0]
        y = edges[0][1]
        if x in edges[1]:
            return x
        return y 

        