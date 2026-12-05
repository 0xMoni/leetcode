"""
160. Intersection of Two Linked Lists
https://leetcode.com/problems/intersection-of-two-linked-lists/
Difficulty: Easy
Topic: Linked List

Approach: Two pointers that switch to the other list's head at the end; both travel lenA + lenB, so they meet at the intersection (or both hit None).
Time: O(n + m)   Space: O(1)
"""

class Solution:
    def getIntersectionNode(self, headA, headB):
        p1 = headA
        p2 = headB
        while p1 is not p2:
            if p1 is None:
                p1 = headB
            else:
                p1 = p1.next
            if p2 is None:
                p2 = headA
            else:
                p2 = p2.next
        return p1
