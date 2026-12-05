# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        # find the biggest sum in the tree.
        # if node is null considered as 0 value
        # if only root is exist maxSum is root itself
        

        maxSum = float('-inf')

        def dfs(node):
            if not node:
                return 0
            nonlocal maxSum

            gain_from_left = max(dfs(node.left), 0)
            gain_from_right = max(dfs(node.right), 0)

            current_total = gain_from_left + gain_from_right + node.val 
            maxSum  = max(maxSum, current_total)

            return node.val + max(gain_from_left, gain_from_right)
        dfs(root)
        return maxSum