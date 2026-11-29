# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isCousins(self, root, x, y):
        """
        :type root: Optional[TreeNode]
        :type x: int
        :type y: int
        :rtype: bool
        """
        ans=[]
        def solve(node,parent,depth):
            if not node:
                return
            if node.val==x or node.val==y:
                ans.append((parent,depth))
            solve(node.left,node,depth+1)
            solve(node.right,node,depth+1)
        solve(root,-1,0)
        node_x,node_y=ans
        return node_x[0]!=node_y[0] and node_x[1]==node_y[1]