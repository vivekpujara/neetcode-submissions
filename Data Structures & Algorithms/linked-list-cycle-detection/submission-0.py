# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True

        return False

"""
naive soln uses hashset (S: O(n)) (store node obj in hashset, not val (want unique))
optimized soln uses 2 pointers (for S: O(1))
T: O(n), max dist btwn slow and fast pointers can be the whole length of the llist
S: O(1), using var pointers, not instantiating any new DS

--

given ll head (which contains the entire llist via linked pointers)
if cycle:
    return True
else:
    return False

(internal) index = beginning (index) of cycle, if exists
if tail node (index=-1) .next pointer points to null, no cycle exists

if index is repeated, then there is a cycle
(if index in seen)

index and tail(pointer) are the key to detecting if a cycle exists in the llist

edge cases
if llist empty, return False
if llist has 1 node only, return False
if tail.next == null, return False

T: O(n)
S: O(n) for naive/brute force soln, O(1) for two pointers/vars

--

first attempt
passed test case 1, but failed test case 2

        curr_ind = 0
        curr_node = head
        seen = collections.defaultdict()

        while head:
            if curr_node.next is None:
                return False
            if curr_ind == -1:
                return False
            seen[curr_ind] = curr_node
            if curr_ind in seen:
                return True
            curr_ind += 1
            curr_node.next

        return False
"""