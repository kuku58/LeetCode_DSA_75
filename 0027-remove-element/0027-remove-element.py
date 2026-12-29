class Solution(object):
    def removeElement(self, nums, val):
        index = 0
        for _ in range(len(nums)):
            if val == nums[index]:
                nums.pop(index)
                nums.append("_")
            else:
                index += 1
        return index
