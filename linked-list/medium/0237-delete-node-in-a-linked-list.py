"""
237. Delete Node in a Linked List
https://leetcode.com/problems/delete-node-in-a-linked-list/
Difficulty: Medium
Topic: Linked List

Approach: No access to head, so copy the next node's value into this node and skip the next node.
Time: O(1)   Space: O(1)
"""

class Solution:
    def deleteNode(self, node):
        node.val = node.next.val
        node.next = node.next.next
