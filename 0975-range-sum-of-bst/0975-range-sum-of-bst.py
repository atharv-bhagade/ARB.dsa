# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        answer = 0

        def preorder(x):
            nonlocal answer
            if (x == None):
                return 
            
            if (x.val >= low and x.val <= high):
                answer += x.val
            
            if (x.val > low):
                preorder(x.left)

            if (x.val < high):
                preorder(x.right)
        preorder(root)
        return answer

        
        