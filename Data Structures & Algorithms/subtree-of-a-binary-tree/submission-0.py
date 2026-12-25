# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def same(root1, root2):

            if root1==None and root2==None:
                return True

            if root1==None or root2==None:
                return False

            if root1.val != root2.val:
                return False

            return same(root1.left, root2.left) and same(root1.right, root2.right)


        def fun(root):

            if root==None:
                return False

            ans = False
            if root.val == subRoot.val:
                ans = same(root, subRoot)

            return ans or fun(root.left) or fun(root.right)

        return fun(root)

        