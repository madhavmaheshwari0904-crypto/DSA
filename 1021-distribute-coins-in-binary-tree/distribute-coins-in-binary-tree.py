# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def distributeCoins(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.ans=0
        def solve(node):
            if node==None:
                return 0
            left=solve(node.left)
            right=solve(node.right)
            self.ans+=abs(left)+abs(right)
            return node.val+left+right-1
        solve(root)
        return self.ans