# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def deleteNode(self, root, key):
        """
        :type root: Optional[TreeNode]
        :type key: int
        :rtype: Optional[TreeNode]
        """
        if root is None:
            return None
        if root.val<key:
            root.right= self.deleteNode(root.right,key)
        elif root.val>key:
            root.left=self.deleteNode(root.left,key)
        else:
            if root.left==None and root.right==None:
                return None
            elif root.left==None and root.right!=None:
                return root.right
            elif root.right==None and root.left!=None:
                return root.left
            else:
                curr=root.right
                while curr.left!=None:
                    curr=curr.left
                root.val=curr.val
                root.right=self.deleteNode(root.right,curr.val)
        return root