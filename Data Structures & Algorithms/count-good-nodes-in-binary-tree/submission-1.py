# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        cnt = 0
        def dfs(root, maxVal):
            nonlocal cnt
            if not root:
                return
            

            if root.val >= maxVal:
                cnt += 1
                maxVal = root.val
                                
            dfs(root.right, maxVal)
            dfs(root.left, maxVal)
            
        dfs(root, float('-inf'))
        return cnt
            
        