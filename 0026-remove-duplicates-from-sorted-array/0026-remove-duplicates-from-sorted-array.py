class Solution(object):

    def removeDuplicates(self, nums):
        previous = 0
        next = 1
        for _ in range(len(nums)-1):
            if nums[previous] == nums[next]:
                nums.pop(previous)
                nums.append("_")

            else:
                previous = next
                next += 1
        return next
