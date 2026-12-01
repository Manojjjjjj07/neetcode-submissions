class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {')':'(', '}':'{', ']':'['}

        for ch in s:
            if ch in brackets:
                if stack and stack.pop() == brackets[ch]:
                    continue
                else:
                    return False
            else:
                stack.append(ch)
        
        return not stack
        