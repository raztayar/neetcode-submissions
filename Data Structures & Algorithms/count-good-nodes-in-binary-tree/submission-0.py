# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def dfs(node: TreeNode, max_in_path):
            nonlocal count
            
            if not node:
                return
            
            if node.val >= max_in_path:
                count += 1
            
            max_in_path = max(node.val, max_in_path)

            dfs(node.left, max_in_path)
            dfs(node.right, max_in_path)

        dfs(root, root.val)
        return count
                
            
            