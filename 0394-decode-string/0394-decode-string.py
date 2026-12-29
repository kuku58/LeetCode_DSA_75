class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        num =""

        for char in s:
            if char == "]": # time to pop
                code = ""
                while(stack[len(stack)-1].isdigit() == False): #until we reach the digit/multiplier
                    letter = stack[len(stack)-1]
                    if letter == "[":
                        stack.pop()
                    else: #if a letter then add it to the code, to find the letters in []
                        code = letter + code
                        stack.pop()
               
                mult = int(stack[len(stack)-1]) # save the multipler
                stack.pop()
                stack.append(code*mult) # multiply and append
            else:
                if char.isdigit() == True: # for it work on digits 10-300
                    num += char
                else:
                    stack.append(num)
                    stack.append(char)
                    num =""
            print(stack)
        return "".join(stack)
