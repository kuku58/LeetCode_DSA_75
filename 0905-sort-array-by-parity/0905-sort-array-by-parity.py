class Solution(object):
    def sortArrayByParity(self, nums):
       sort = []

       for num in nums:
        if (num % 2) == 0:
            sort.insert(0,num)
        else:
            sort.append(num)
        

       return sort
