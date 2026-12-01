# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        # swap the children
        tmp = root.left  # save this left child node before it get overwritten in next step
        root.left = root.right
        root.right = tmp

        # recursively invert each subtree
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root

"""
T: O(n)
S: O(h)

note:
BT is a tree where there are 2 child nodes per level (left and right)

input
root (BT)

do
invert the BT

output
return inverted_root

so what we need to do is:
keep root node as is
then as we traverse each level of the BT
we swap the left and right nodes
once all levels are swapped
return the inverted BT root

handle
if input root null
return null inverted root
what if there's only 1 node? just return that node (inv)
node vals CAN be negative, account for this as necessary

time
traverse each level of the BT in order (naive)
is there an optimized way to do this?
O(n), visit each node once

space
do we need to store the inverted tree in a new DS? (naive)
or can we do in place w/ multiple pointers/vars? (optimized)
O(1)?
O(h), recursive call stack (O(logn) for balanced tree, O(n) for worst-case skewed BT)

traversal
DFS, stack (not needed in recursive solution), pre-order?

method:
iterative
recursive? yes
"""