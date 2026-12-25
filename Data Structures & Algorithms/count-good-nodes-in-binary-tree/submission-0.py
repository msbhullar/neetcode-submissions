# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def fun (root, maxi):

            if root==None:
                return 0

            add = 0
            if root.val >= maxi:
                add = 1

            leftt = fun(root.left, max(maxi, root.val))
            rightt = fun(root.right, max(maxi, root.val))

            return add + leftt + rightt

        return fun(root, -float('inf'))
        


        