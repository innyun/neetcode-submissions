# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def sameTree(self, a, b):
        if not a and not b:
            return True
        if not a and b or not b and a:
            return False
        if a.val != b.val:
            return False
        return self.sameTree(a.left, b.left) and self.sameTree(a.right, b.right)
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root or not subRoot:
            return False
        t = False
        if root.val == subRoot.val:
            t = self.sameTree(root, subRoot) 
        return t or self.isSubtree(root.right, subRoot) or self.isSubtree(root.left, subRoot)
        