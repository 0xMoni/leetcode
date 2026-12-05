"""
92. Reverse Linked List II
https://leetcode.com/problems/reverse-linked-list-ii/
Difficulty: Medium
Topic: Linked List

Approach: Walk to the node before `left`, reverse the next (right - left + 1) nodes, then reconnect both ends.
Time: O(n)   Space: O(1)
"""

class Solution:
    def reverseBetween(self, head, left, right):
        dummy = ListNode(0)
        dummy.next = head
        leftprev, curr = dummy, head
        for i in range(left - 1):
            leftprev, curr = curr, curr.next
        prev = None
        for i in range(right - left + 1):
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        leftprev.next.next = curr
        leftprev.next = prev
        return dummy.next
