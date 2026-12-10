class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        track = {')': '(', '}': '{', ']':'['}

        res = False

        for i in s:
            if i in track:
                if stack and stack[-1] == track[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)

        return len(stack) == 0


