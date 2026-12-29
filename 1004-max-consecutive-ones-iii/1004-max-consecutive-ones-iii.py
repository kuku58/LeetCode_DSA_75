class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        best = 0
        zeros = 0
        
        for right in range(len(nums)):
            if nums[right] == 0:# if equals to zero add the number of zeros to equalte with k
                zeros += 1
            while zeros > k: # use while to remove all the zeros so the window has exactly 3 zeros 
                if nums[left] == 0:  
                    zeros -= 1
                left += 1
            best = max(best, right - left + 1) #max at each iterations because all the elements in the window are 1's 
        return best
