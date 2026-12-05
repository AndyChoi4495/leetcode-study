# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        # if current root is bigger than their parants and ancestors => good node
        # first root is must be good node if exist
        # using dfs to compare the node val with biggest node val thru the path
        # first biggest node is start root val

        if not root:
            return 0
        count = 0

        def dfs(r, largest):
            nonlocal count
            if not r:
                return
            if r.val >= largest:
                count += 1
                largest = r.val
            dfs(r.left, largest)
            dfs(r.right, largest)

        dfs(root, root.val)
        return count
            
        