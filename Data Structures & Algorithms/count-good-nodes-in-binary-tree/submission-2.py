# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        res = 0

        def dfs(root, largest):
            nonlocal res

            if not root:
                return 

            if root.val >= largest:
                res += 1
                largest = root.val
            
            dfs(root.right, largest)
            dfs(root.left, largest)

        dfs(root, root.val)
    
        return res
             
        