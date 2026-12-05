# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        # find the lowest ancestor
        # p and q, both will meet at root if both are located in left and right tree
        # if they are in same tree (either right or left) find the subTree root
        # they will alway meet at the root or subRoot
        # BST tree and all node values are unique, it means compare the value to find where are located

        # is p > root or not go left like this
        # I need to track the levels
         
        
        
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        elif p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
        else:
            return root

        