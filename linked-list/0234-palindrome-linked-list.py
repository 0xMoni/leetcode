"""
234. Palindrome Linked List
https://leetcode.com/problems/palindrome-linked-list/
Difficulty: Easy
Topic: Linked List

Approach: Find the middle with slow/fast, reverse the second half, then compare both halves node by node.
Time: O(n)   Space: O(1)
"""

class Solution:
    def isPalindrome(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = None
        curr = slow
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        first = head
        second = prev
        while second:
            if first.val != second.val:
                return False
            first = first.next
            second = second.next
        return True
