# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # root exist? if not if one of them is not exist return False
        # if both roots do not exist, return True There are saem
        # using DFS to check left node and right node is same.
        # if p or q is not exist one is not, it is False 
        # one of the children does not match  whole tree is not match
        
        if not p and not q: 
            return True

        if p and q and p.val == q.val:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        else:
            return False    
        