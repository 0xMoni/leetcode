"""
155. Min Stack
https://leetcode.com/problems/min-stack/
Difficulty: Medium
Topic: Stack
Variant: Space optimized

Approach: Only push onto min_stack when val is a new minimum (<= current min, so duplicates are kept). On pop, remove from min_stack only if the popped value equals the current min.
Time: all operations O(1)   Space: O(n) worst case, but min_stack only grows when a new minimum appears
"""

class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:
        if self.stack[-1] == self.min_stack[-1]:
            self.min_stack.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
