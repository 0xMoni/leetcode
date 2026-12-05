"""
206. Reverse Linked List
https://leetcode.com/problems/reverse-linked-list/
Difficulty: Easy
Topic: Linked List

Approach: Iterative pointer reversal: walk the list, flipping each node's next to point at prev.
Time: O(n)   Space: O(1)
"""

class Solution:
    def reverseList(self, head):
        prev = None
        curr = head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        return prev
