"""
232. Implement Queue using Stacks
https://leetcode.com/problems/implement-queue-using-stacks/
Difficulty: Easy
Topic: Stack

Approach: Two stacks; push onto s1. For pop/peek, if s2 is empty, move everything from s1 to s2 (reversing the order), so s2's top is the oldest element.
Time: push/empty O(1), pop/peek amortized O(1)   Space: O(n)
"""

class MyQueue:


    def __init__(self):
        self.s1 = []
        self.s2 = []


    def push(self, x: int) -> None:
        self.s1.append(x)


    def pop(self) -> int:
        n = len(self.s1)
        if not self.s2:
            for i in range(n):
                y = self.s1.pop()
                self.s2.append(y)
        return self.s2.pop()


    def peek(self) -> int:
        n = len(self.s1)
        if not self.s2:
            for i in range(n):
                y = self.s1.pop()
                self.s2.append(y)
        return self.s2[-1]


    def empty(self) -> bool:
        return not self.s1 and not self.s2



# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
