class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = [asteroids[0]]

        for i in range(1, len(asteroids)): #goes for every element in the list
            n = len(stack)-1
            num2 = asteroids[i]

            if not stack: #if empty append and go to the next iteration 
                stack.append(asteroids[i])
                continue
            num1 = stack[n]
            
            while(self.isOpposite(num1, num2) == True):
                    if(abs(num1) == abs(num2)): #if equal destroy each other and break
                        stack.pop()
                        break

                    elif(abs(num1) < abs(num2)):# if the number in the stack is less than then pop()
                        
                        if(len(stack) == 1):# if it reaches the last element, then pop() and append the bigger number
                            stack.pop()
                            stack.append(num2)
                            break
                        else:
                            stack.pop()
                    # if the number in the stack is greater dont do anything, just break the loop
                    else:
                        break

                    num1 = stack[len(stack)-1]# update

            if self.isOpposite(num1, num2) == False:
                stack.append(num2) # if not opposite update
            
        return stack

            



                 

    # they are only opposite when the number in the stack positive and the element is negative     
    def isOpposite(self, num1, num2):
       
        if(num1 > 0 and num2 < 0):
            return True
        else:
            return False
