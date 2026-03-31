class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {")": "(", "]": "[", "}": "{"}
        stack = []
        for i in s:
            if i not in closeToOpen:
                stack.append(i)
            else:
                if not stack or stack[-1] != closeToOpen[i]:
                    return False
                stack.pop()
        return not stack

        