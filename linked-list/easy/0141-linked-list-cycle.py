"""
141. Linked List Cycle
https://leetcode.com/problems/linked-list-cycle/
Difficulty: Easy
Topic: Linked List

Approach: Floyd's tortoise and hare: if there's a cycle, fast eventually meets slow.
Time: O(n)   Space: O(1)
"""

class Solution:
    def hasCycle(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
