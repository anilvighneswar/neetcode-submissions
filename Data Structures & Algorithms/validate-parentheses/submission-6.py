class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {")": "(", "]": "[", "}": "{"}
        stack = []
        for i in s:
            if i not in closeToOpen:
                stack.append(i)
            else:
                if not stack:
                    return False
                if stack[-1] != closeToOpen[i]:
                    return False
                else:
                    stack.pop()
        return True if not stack else False

        