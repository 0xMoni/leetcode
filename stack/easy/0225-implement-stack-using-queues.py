"""
225. Implement Stack using Queues
https://leetcode.com/problems/implement-stack-using-queues/
Difficulty: Easy
Topic: Stack

Approach: Single queue; after each push, rotate the previous n-1 elements behind the new one so the newest element is always at the front.
Time: push O(n), pop/top/empty O(1)   Space: O(n)
"""

class MyStack:


    def __init__(self):
        self.q = deque()


    def push(self, x: int) -> None:
        self.q.append(x)
        n = len(self.q)
        for i in range(n-1):
            y = self.q.popleft()
            self.q.append(y)


    def pop(self) -> int:
        return self.q.popleft()


    def top(self) -> int:
        return self.q[0]


    def empty(self) -> bool:
        return not self.q



# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
