# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def dfs(node, height):
            if node is None:
                return 0
            
            return 1 + max(dfs(node.left, height), dfs(node.right, height))
        
        return dfs(root, 0)