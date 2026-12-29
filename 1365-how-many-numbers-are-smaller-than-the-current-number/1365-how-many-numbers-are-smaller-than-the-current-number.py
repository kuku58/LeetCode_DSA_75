class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        size = len(nums)
        count = [0] * size
        target = 0

        for i in range(size):
            for j in range(size):
                if nums[i] > nums[j]:
                    count[target]+= 1
            target += 1
        return count
