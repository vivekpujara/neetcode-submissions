# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # base/null (exit) case
        if not root:
            return 0  # also immediately returns 0 if BT root is null

        # recursion of subtrees (left and right, for current instance 'self')  
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)          

        return (1 + max(left_depth, right_depth))  # function add operation is here, '1+'

"""
DFS, recursion call stack unwinding, post-order traversal
count from root node (inclusive)
if null, return None

T: O(n), visit each node once
S: O(h), call stack space (h frames), (O(log n) balanced, O(n) skewed

"""