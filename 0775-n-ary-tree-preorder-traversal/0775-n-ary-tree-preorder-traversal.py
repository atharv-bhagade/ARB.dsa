"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def preorder(self, root: 'Node') -> List[int]:
        ans = []

        def preOrdered(x):
            if (x == None):
                return 
            else:
                ans.append(x.val)
                for i in x.children : 
                    preOrdered(i)
        preOrdered(root)
        return ans        