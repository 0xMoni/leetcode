"""
Evaluate Prefix Expression
Source: Practice (not a LeetCode problem)
Topic: Stack

Approach: Same as postfix evaluation, but scan the tokens right to left. Push numbers; on an operator, the first pop is the LEFT operand (a) and the second is the right (b), then push a (op) b. Division truncates toward zero with int(a / b).
Time: O(n)   Space: O(n)
"""

def evalPrefix(tokens):
    stack = []
    for ch in reversed(tokens):
        if ch not in ["+", "-", "*", "/"]:
            stack.append(int(ch))
        else:
            a = stack.pop()
            b = stack.pop()

            if ch == "+":
                stack.append(a + b)
            elif ch == "-":
                stack.append(a - b)
            elif ch == "*":
                stack.append(a * b)
            elif ch == "/":
                stack.append(int(a / b))

    return stack[-1]
