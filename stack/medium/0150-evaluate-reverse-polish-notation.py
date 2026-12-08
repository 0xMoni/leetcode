"""
150. Evaluate Reverse Polish Notation
https://leetcode.com/problems/evaluate-reverse-polish-notation/
Difficulty: Medium
Topic: Stack

Approach: Push numbers onto a stack. On an operator, pop b then a, push a (op) b. Division uses int(a / b) to truncate toward zero, as the problem requires.
Time: O(n)   Space: O(n)
"""

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for ch in tokens:
            if ch not in ["+", "-", "*", "/"]:
                stack.append(int(ch))
            else:
                b = stack.pop()
                a = stack.pop()

                if ch == "+":
                    stack.append(a + b)
                elif ch == "-":
                    stack.append(a - b)
                elif ch == "*":
                    stack.append(a * b)
                elif ch == "/":
                    stack.append(int(a / b))

        return stack[-1]
