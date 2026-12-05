import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        output = tokens[0]
        operations = {"+": operator.add, "-": operator.sub, 
                    "*": operator.mul, "/": operator.truediv}

        for i in range(len(tokens)):
            if stack and tokens[i] in operations:
                num = stack.pop()
                num2 = stack.pop()
                output = operations[tokens[i]](int(num2), int(num))
                stack.append(output)
            else:
                stack.append(tokens[i])

        return int(output)

