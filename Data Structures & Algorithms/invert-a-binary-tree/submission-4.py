# https://neetcode.io/problems/invert-a-binary-tree/solution 
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
Breath first - level by level traversal using FIFO queue 
pick all node at a level,
Start process each node, ie remove the node and add its children in the queue 
once level is done, start processing nodes- remove it and add its children in the queue and repeat untill the queue is empty. 
Then return node 
"""
from collections import deque
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        stack = deque([root])
        while stack: 
            node = stack.pop()
            node.left, node.right = node.right, node.left
            if node.left: 
                stack.append(node.left)
            if node.right:
                stack.append(node.right)

        return root 


        
        


        