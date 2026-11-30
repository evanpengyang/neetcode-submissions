class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching = {"}":"{", ")":"(", "]":"["}

        for char in s:
            if char in matching:
                if len(stack) >= 1 and stack.pop() == matching[char] :
                    continue
                else:
                    return False
            else: 
                stack.append(char)
        
        return len(stack) == 0
