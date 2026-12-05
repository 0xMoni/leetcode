"""
876. Middle of the Linked List
https://leetcode.com/problems/middle-of-the-linked-list/
Difficulty: Easy
Topic: Linked List

Approach: Slow/fast pointers: fast moves 2 steps, slow moves 1; when fast ends, slow is at the middle (second middle for even length).
Time: O(n)   Space: O(1)
"""

class Solution:
    def middleNode(self, head):
        p1 = head
        p2 = head
        while p2 is not None and p2.next is not None:
            p1 = p1.next
            p2 = p2.next.next
        return p1
