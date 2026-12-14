# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        cur = root

        while cur:
            if p.val > cur.val and q.val > cur.val:
                cur = cur.right
            elif p.val < cur.val and q.val < cur.val:
                cur = cur.left
            else:
                return cur

"""
brute force
seen hashmap/set/deque stack/queue?
find p and q first
then iterate backward until LCA found (if an LCA is p or q, return that immediately)
handle nulls, negatives, edges casese
optimize up from brute force (may need additional iterations and DS) to BS / two pointers?
binary search? recursive?
fundamentally, is this like recursive BFS or DFS?
appears we only need to return the LCA node (location trigger can be if there's a p/q split)
just need while loop instead of recursion
won't necessarily need to visit every node in the BST
just use pointers
T: O(logn)
S: O(1)

--
first attempt

lca = root.val
        left_child = root.left
        right_child = root.right

        if not root:
            return None

        if not left_child and not right_child:
            return lca

        while root and p and q:
            if left_child and right_child == p:
                if right_child == q:
                    return lca
            self.lowestCommonAncestor(left_child, p, q)
            self.lowestCommonAncestor(right_child, p, q)
        
        return lca
"""