# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        if root == None or root.val == p.val or root.val == q.val:
            return root

        leftt = self.lowestCommonAncestor(root.left, p, q)
        rightt = self.lowestCommonAncestor(root.right,p,q)

        if leftt and rightt:
            return root

        return leftt or rightt


        