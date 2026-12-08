"""
Infix to Postfix
Source: Practice (not a LeetCode problem)
Topic: Stack

Approach: Operands go straight to the output. Operators wait on a stack, and before pushing one, pop any operator with higher precedence (or equal precedence, unless it's '^', which is right-associative). '(' is pushed; ')' pops until the matching '('. At the end, pop everything left.
Time: O(n)   Space: O(n)
"""

def infixToPostfix(s):
    stack = []
    output = []
    precedence = {'+': 1, '-': 1, '*': 2,
                  '/': 2, '%': 2, '^': 3}

    for ch in s:
        if ch.isalnum():
            output.append(ch)

        elif ch == "(":
            stack.append(ch)

        elif ch == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()

        else:
            while (stack and stack[-1] != "(" and
                   (precedence[stack[-1]] > precedence[ch] or
                   (precedence[stack[-1]] == precedence[ch] and ch != "^"))):
                output.append(stack.pop())
            stack.append(ch)

    while stack:
        output.append(stack.pop())

    return "".join(output)
