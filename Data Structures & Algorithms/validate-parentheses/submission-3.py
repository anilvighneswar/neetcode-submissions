class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {")": "(", "]": "[", "}": "{"}
        keys = ["(","[","{"]
        stack = []
        for i in s:
            if i in keys:
                stack.append(i)
            else:
                if not stack:
                    return False
                if stack[-1] != closeToOpen[i]:
                    return False
                else:
                    stack.pop()
        if len(stack)==0:
            return True
        return False 

        