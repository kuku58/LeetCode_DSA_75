# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':

        if root is None or root is p or root is q: # Pass the value if it found or None
             return root
        
        left = self.lowestCommonAncestor(root.left, p, q)#search every node to the left
        right = self.lowestCommonAncestor(root.right, p, q)#search every node to the right


        if left and right: #if a root has both the left and right then we find the LCA
            return root
        return left or right # another wise pass the value
 
       
        
        