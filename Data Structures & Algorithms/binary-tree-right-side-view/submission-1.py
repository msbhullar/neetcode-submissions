# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        my_map = defaultdict(list)

        def fun (root, level):

            if root == None:
                return 

            my_map[level].append(root.val)
            fun(root.right, level+1)
            fun(root.left, level+1)

        ans = []

        fun(root, 0)
        for i in list(my_map.values()):
            ans.append(i[0])

        return ans 


        

        