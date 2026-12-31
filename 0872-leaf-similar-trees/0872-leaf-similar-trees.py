# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        
        def forBoth(node, leaves): # create a method for both roots
            if node is None:
                return
            if node.left is None and node.right is None: # if the next node is none then it is a leaf
                leaves.append(node.val)
                return
            
            #move through the tree
            left = forBoth(node.left, leaves)
            right= forBoth(node.right, leaves)

            return leaves
        
        #call the function
        leaves1 = []
        leaves2 = []
        forBoth(root1, leaves1)
        forBoth(root2,leaves2)

        if leaves1 == leaves2:
            return True
        else:
            return False
