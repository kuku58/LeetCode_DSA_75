class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        position = 0
        for i in range(len(nums)):
            if(nums[i] !=0):
                nums[position] = nums[i]
                if position != i: 
                    nums[i] = 0 # only if it moved 
                
                position+=1
        return nums
