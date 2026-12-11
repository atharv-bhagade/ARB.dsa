"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        ans = []

        def postorder(x):
            if (x == None):
                return
            else:
                for i in x.children:
                    postorder(i)
                ans.append(x.val)

        postorder(root)
        return ans