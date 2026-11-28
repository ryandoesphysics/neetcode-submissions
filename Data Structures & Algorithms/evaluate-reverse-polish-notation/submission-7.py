class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            try:
                num = int(tokens[i])
                stack.append(num)
            except ValueError:
                op2 = stack.pop()
                op1 = stack.pop()
                if tokens[i] == "+":
                    n = op1 + op2
                elif tokens[i] == "-":
                    n = op1 - op2
                elif tokens[i] == "*":
                    n = op1 * op2
                elif tokens[i] == "/":
                    n = int(op1 / op2)
                else:
                    continue
                stack.append(n)

        return int(stack[0])