class Solution:
    def isValid(self, s: str) -> bool:

        map = {
            '(':')',
            '[':']',
            '{':'}'
        }

        if len(s) % 2 != 0:
            return False
        
        stack = []

        for p in s:

            if p in map:
                stack.append(p)
            else:
                if not stack or map[stack[-1]] != p:
                    return False
                stack.pop()
                
        return len(stack) == 0