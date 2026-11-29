# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def maxLevelSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        if root is None:
            return 0
        sum_maxi=float('-inf')
        ans=0
        q=deque()
        q.append(root)
        level=1
        while q:
            curr=0
            for v in range(len(q)):
                node=q.popleft()
                curr+=node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if curr>sum_maxi:
                sum_maxi=curr
                ans=level
            level+=1
        return ans