"""
21. Merge Two Sorted Lists
https://leetcode.com/problems/merge-two-sorted-lists/
Difficulty: Easy
Topic: Linked List

Approach: Dummy head + tail pointer; repeatedly attach the smaller front node, then attach whatever list remains.
Time: O(n + m)   Space: O(1)
"""

class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(0)
        temp = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                temp.next = list1
                list1 = list1.next
            else:
                temp.next = list2
                list2 = list2.next
            temp = temp.next
        if list1:
            temp.next = list1
        else:
            temp.next = list2
        return dummy.next
