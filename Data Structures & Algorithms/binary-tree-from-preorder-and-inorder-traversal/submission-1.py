# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        my_map = defaultdict(int)
        for i in range(len(inorder)):
            my_map[inorder[i]] = i

        i = 0
        def fun(start, end):
            nonlocal i
            if start>=end:
                return None 
            node = TreeNode(preorder[i])
            i +=1
            node.left = fun(start, my_map[node.val])
            node.right = fun(my_map[node.val]+1, end)

            return node

        return fun(0, len(inorder))
        