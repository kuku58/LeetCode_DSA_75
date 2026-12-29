class Solution(object):
    def applyOperations(self, nums):
        count = 0
        for i in range(len(nums) - 1):
            if nums[i] == nums[i+1]:
                nums[i] = nums[i] * 2
                nums[i+1] = 0
            if nums[i] == 0:
                count += 1

        for i in range(count):
            nums.remove(0)
            nums.append(0)
        return nums
