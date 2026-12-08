"""
155. Min Stack
https://leetcode.com/problems/min-stack/
Difficulty: Medium
Topic: Stack

Approach: Keep a second stack in parallel where each entry is the minimum so far; push the smaller of val and the current min, pop both together, and getMin reads its top.
Time: all operations O(1)   Space: O(n)
"""

class MinStack:


    def __init__(self):
        self.stack =[]
        self.min_stack = []


    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            if val <= self.min_stack[-1]:
                self.min_stack.append(val)
            else:
                self.min_stack.append(self.min_stack[-1])


    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()


    def top(self) -> int:
        return self.stack[-1]


    def getMin(self) -> int:
        return self.min_stack[-1]



# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
