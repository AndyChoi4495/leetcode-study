# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # abstract the data from each pre-order and in-order to make tree
        # pre-order alway first node is root
        # in-order traversal if know the root, left side of root is root.left and right is same
        if not preorder or not inorder:
            return None

        root_val = preorder[0]
        mid = inorder.index(root_val)
        print(mid)

        left_inorder = inorder[:mid] # 2
        right_inorder = inorder[mid + 1:] # 3,4

        left_preorder = preorder[1: mid + 1]
        right_preorder = preorder[mid + 1 :]

        root = TreeNode(preorder[0])
        root.left = self.buildTree(left_preorder, left_inorder)
        root.right = self.buildTree(right_preorder, right_inorder)

        return root

        

       

        
        