import math
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result =[]
        prefix= 1
        suffix = 1
        n = len(nums)
        
       
       # find the prefixs of the number by going back from the index of the number
        for i in range(n):
            if(i==0):
                prefix=1
            else:
                prefix = prefix * nums[i-1]
            result.append(prefix)
       
       # find the suffix of the number starting from end
        for i in range(n): 
            index = (n-1)-i
            if(index == n-1):
                suffix = 1
            else:
                suffix = suffix * nums[index + 1]
            result[index] = suffix *  result[index]
        

        return result  
            
        
           
         