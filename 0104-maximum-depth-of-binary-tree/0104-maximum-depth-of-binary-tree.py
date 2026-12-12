# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        maxi = 0

        def gotakhor(x,y):
            if (x == None):
                nonlocal maxi
                maxi = max(maxi,y)

            else :
                gotakhor(x.right , y+1)
                gotakhor(x.left , y+1)

        gotakhor(root,0)
        return maxi