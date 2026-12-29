class Solution:
    def longestSubarray(self, nums: list[int]) -> int:

        left = -1 # to regulate the sum when thre is zero at the strat
        currOnes = 0 # stores the number of ones before the zero, to add it up for the nexr
        best = 0 # best number of ones 
        for pos in range(len(nums)):
            if(nums[pos] == 0) :# if zero count the number of ones before this zeo
                prevOnes = pos - left - 1  
                best = max(best, currOnes + prevOnes) 
                currOnes = prevOnes
                left = pos
            elif(pos==(len(nums) -1)):# when it reaches the end of the loop the calculations for previous ones changes
                best = max(currOnes + (pos-left), best)
    
                
        if(left == -1): # if left is -1 there are no zeros in the array
            best = len(nums) - 1
        return best
