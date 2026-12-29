class Solution(object):
    def missingNumber(self, nums):
        my_list = sorted(nums)
        n = len(my_list)
        for index, num in enumerate(my_list):
            if index != num:
                return index
            if n != my_list[n-1]:
                return n
            n -= 1
