# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        

        # store same level values in array
        # Do I need to check the level? 
        # DSF recursively check the level if they are same level add into array
        # define the level of the array
        # 2D array index 0 is level 0, index 1 is level 1 ex) index 0 => [1] , index 1 => [2, 3]
        # I need to track the level to add value in correct index

        res = []
        level = 0

        def dfs(r, level):
            nonlocal res
            if not r:
                return
            if len(res) == level:
                res.append([])
            res[level].append(r.val) 
            dfs(r.left, level + 1)
            dfs(r.right, level + 1)

        dfs(root, level)
        return res
                    


