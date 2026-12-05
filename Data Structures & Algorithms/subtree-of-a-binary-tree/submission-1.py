class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        # Subtree must have same as children
        # one of the children is not same as root tree, it is False
        # tree could be empty (None)? If both are None is it True?
        # Subtree is None -> always True
        # using dfs to check they are have same children.
        # first find the start root. => how to find it? 
        if not subRoot:
            return True
        if not root:
            return False

        def sameTree(r, s):
            if not r and not s:
                return True
            if not r or not s:
                return False
            if r.val != s.val:
                return False
            return sameTree(r.left, s.left) and sameTree(r.right, s.right)
                
        if sameTree(root, subRoot):
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)