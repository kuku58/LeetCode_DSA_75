class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left = 0
        rightSum = sum(nums) #sums of all the numbers 
        leftSum = 0

        for index, num in enumerate(nums):
            rightSum = rightSum - nums[index] # to move to left substract the current number 
            leftSum = leftSum + left # to moveto right add the previous number at left
            if(rightSum == leftSum):
                return index
            left = nums[index] # save this to add to the next one 
        return -1
