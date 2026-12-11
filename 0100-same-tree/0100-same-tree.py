# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        answer1 = []
        answer2 = []
        def postorder(x,y):
            if (x == None):
                y.append(101)
                return
            else:
                postorder(x.left,y)
                postorder(x.right,y)
                y.append(x.val)
        
        postorder(p,answer1)
        postorder(q,answer2)
        return answer1 == answer2

        