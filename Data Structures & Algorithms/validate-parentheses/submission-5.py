class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for char in s:
            if char == '}':
                if len(stack) >= 1 and stack.pop() == '{' :
                    continue
                else:
                    return False
            elif char == ']':
                if len(stack) >= 1 and stack.pop() == '[':
                    continue
                else:
                    return False
            elif char == ')':
                if len(stack) >= 1 and stack.pop() == '(':
                    continue
                else:
                    return False
            else: 
                stack.append(char)
        
        return len(stack) == 0
