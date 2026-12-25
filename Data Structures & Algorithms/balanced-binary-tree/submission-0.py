# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        ans =True
        def fun(root):
            nonlocal ans
            if root==None:
                return 0

            rightt = fun(root.right)
            leftt = fun(root.left)

            if abs(leftt-rightt) > 1:
                ans = False

            return 1 + max(rightt,leftt)

        fun(root)
        return ans 
        