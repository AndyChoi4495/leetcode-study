# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        # binary tree, so we need to store the value from left side and root and right

        res = []

        def dfs(root):
            nonlocal res
            if not root:
                return

            dfs(root.left)
            res.append(root.val)
            dfs(root.right)
            
        dfs(root)
        return res[k-1]