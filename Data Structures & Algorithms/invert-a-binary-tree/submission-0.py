# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
Go to depth first 
while coming up, 
if both l and r, switch 
else if l go deeper and switch 
else if r go deeper and switch 
repeat recurlively 
if parent is null - that is the root reutnr 
"""

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return 
        temp = root.right
        root.right = self.invertTree( root.left)
        root.left = self.invertTree(temp)
        return root

        
        


        