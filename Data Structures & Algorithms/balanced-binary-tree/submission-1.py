# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        # check the depth and compare left and right
        # if left right diff is more than 1, it is False
        # else True, using Depth first search, check if children is
        # unbalanced, whole tree is unbalanced.
        def dfs(root):
            if not root:
                return 0
            
            leftH = dfs(root.left)
            if leftH == -1:
                return -1

            rightH = dfs(root.right)
            if rightH == -1:
                return -1

            if abs(rightH - leftH) > 1:
                return -1
            else:
                return max(leftH, rightH) + 1
        return dfs(root) != -1
        


