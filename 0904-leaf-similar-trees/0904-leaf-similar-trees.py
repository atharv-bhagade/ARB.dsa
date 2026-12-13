# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        ans1 = []
        ans2 = []
        def rootTeller(x,ans):
            if(x == None):
                return 
            if (x != None) and (x.left == None and x.right == None) :
                ans.append(x.val)
                return
            else:
                rootTeller(x.right,ans)
                rootTeller(x.left,ans)
        
        rootTeller(root1,ans1)
        rootTeller(root2,ans2)
        return ans1 == ans2