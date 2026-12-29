class Solution:
    def removeStars(self, s: str) -> str:
        stack = []
        for char in s:
            if stack and char == "*":
                stack.pop() #only if there is a value
            else:
                stack.append(char)

        return ''.join(stack) #back to string
