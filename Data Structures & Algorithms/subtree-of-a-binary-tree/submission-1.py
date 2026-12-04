# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def sameStruct(a, b):
            if not a and not b:
                return True

            if a and b and a.val == b.val: 
                return sameStruct(a.left, b.left) and sameStruct(a.right, b.right)

        def checkForSubtreeRoot(root, subroot):
            # Base case 
            if not subroot: 
                return True
            if not root: 
                return False 

            if sameStruct(root, subroot):
                return True

            # Recursive 
            return (checkForSubtreeRoot(root.left, subRoot) or 
                    checkForSubtreeRoot(root.right, subRoot))

        return checkForSubtreeRoot(root, subRoot)
        