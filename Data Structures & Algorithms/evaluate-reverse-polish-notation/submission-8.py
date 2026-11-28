class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            try:
                stack.append(int(tokens[i]))
            except ValueError:
                op2 = stack.pop()
                op1 = stack.pop()
                if tokens[i] == "+":
                    stack.append(op1 + op2)
                    continue
                if tokens[i] == "-":
                    stack.append(op1 - op2)
                    continue
                if tokens[i] == "*":
                    stack.append(op1 * op2)
                    continue
                if tokens[i] == "/":
                    stack.append(int(op1 / op2))

        return int(stack[0])