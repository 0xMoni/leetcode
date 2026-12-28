"""
844. Backspace String Compare
https://leetcode.com/problems/backspace-string-compare/
Difficulty: Easy
Topic: Stack

Approach: Build each final string with its own stack: push letters, and on '#' pop the last letter if there is one. Then compare the two results.
Time: O(n + m)   Space: O(n + m)
"""

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s1 = []
        s2 = []

        for ele in s:
            if ele == "#":
                if s1:
                    s1.pop()
            else:
                s1.append(ele)

        for ele in t:
            if ele == "#":
                if s2:
                    s2.pop()
            else:
                s2.append(ele)

        return "".join(s1) == "".join(s2)
