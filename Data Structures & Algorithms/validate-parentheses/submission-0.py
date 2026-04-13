class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching = {')' : '(', ']' : '[', '}' : '{'}
        
        for char in s:
            # handle unclosed brackets; the ending bracket
            if char in matching.keys():
                if stack and stack[-1] == matching[char]:
                    stack.pop()
                else: # brackets are not closed in order
                    return False
            # handles the starting bracket
            else:
                stack.append(char)
        
        return True if not stack else False
            
