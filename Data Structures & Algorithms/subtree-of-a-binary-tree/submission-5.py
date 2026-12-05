# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        ''' 
        find the first matched root after that check left and right node.
        if one node is not matched, return False

        
        '''
        if not subRoot:
            return True
        
        if not root:
            return False
        
        if self.dfs(root, subRoot):
            return True

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)


    def dfs(self, r, sub):
        if not r and not sub:
            return True

        if r and sub and r.val == sub.val:
            return self.dfs(r.right, sub.right) and self.dfs(r.left, sub.left)
        
