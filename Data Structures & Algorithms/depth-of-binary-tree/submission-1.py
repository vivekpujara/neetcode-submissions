# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        depth = 0

        if not root:
            return 0  # immediately returns 0 if BT root is null

        # do core operation
        if root.left:
            depth += 1
        if root.right:
            depth += 1

        #recursion of subtrees (left and right, for current instance self)  
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)          

        return (1 + max(left_depth, right_depth))

"""
DFS, pre-order traversal?
count from root node (inclusive)
if null, return None
recurse?
pointers? (to opt space)

T: O(n)?
S: O(h)?

"""