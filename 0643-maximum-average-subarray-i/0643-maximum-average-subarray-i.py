class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

        left =0
        best = float('-inf') #for it to work for negative numbers 
        sums = 0 

        for right, num in enumerate(nums):
            sums+=num
            if(right-left + 1 == k):
                best = max(best, sums/k)
                sums-=nums[left]
                left+=1
                
        
        return best
