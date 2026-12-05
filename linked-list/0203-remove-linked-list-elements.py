"""
203. Remove Linked List Elements
https://leetcode.com/problems/remove-linked-list-elements/
Difficulty: Easy
Topic: Linked List

Approach: Strip matching nodes from the head first, then skip any later node whose value matches.
Time: O(n)   Space: O(1)
"""

class Solution:
    def removeElements(self, head, val):
        while head is not None and head.val == val:
            head = head.next
        if head is None:
            return None
        temp = head
        while temp.next is not None:
            if temp.next.val == val:
                temp.next = temp.next.next
            else:
                temp = temp.next
        return head
