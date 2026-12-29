class Solution(object):
    def maxProduct(self, nums):
        max = 0
        for i in range(len(nums)):
            for j in range(1, len(nums)):
                if (i==j):
                    continue
                if((nums[i]-1)*(nums[j]-1)>= max):
                    max =(nums[i]-1)*(nums[j]-1)
        return max
