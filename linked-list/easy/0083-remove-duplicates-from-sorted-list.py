"""
83. Remove Duplicates from Sorted List
https://leetcode.com/problems/remove-duplicates-from-sorted-list/
Difficulty: Easy
Topic: Linked List

Approach: List is sorted, so duplicates are adjacent: skip next while it equals current, else advance.
Time: O(n)   Space: O(1)
"""

class Solution:
    def deleteDuplicates(self, head):
        temp = head
        while temp and temp.next:
            if temp.val == temp.next.val:
                temp.next = temp.next.next
            else:
                temp = temp.next
        return head
