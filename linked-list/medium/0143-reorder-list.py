"""
143. Reorder List
https://leetcode.com/problems/reorder-list/
Difficulty: Medium
Topic: Linked List

Approach: Split at the middle, reverse the second half, then weave the two halves together alternately.
Time: O(n)   Space: O(1)
"""

class Solution:
    def reorderList(self, head):
        if head is None or head.next is None:
            return
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None
        prev = None
        curr = second
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        first = head
        second = prev
        while second is not None:
            save = first.next
            save2 = second.next
            first.next = second
            second.next = save
            first = save
            second = save2
