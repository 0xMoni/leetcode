"""
2390. Removing Stars From a String
https://leetcode.com/problems/removing-stars-from-a-string/
Difficulty: Medium
Topic: Stack

Approach: Push letters onto a stack; on '*', pop the closest letter to its left. The problem guarantees there is always one to pop. Join what remains.
Time: O(n)   Space: O(n)
"""

class Solution:
    def removeStars(self, s: str) -> str:
        stack = []

        for ele in s:
            if ele == "*":
                stack.pop()
            else:
                stack.append(ele)

        return "".join(stack)
