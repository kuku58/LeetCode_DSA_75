class Solution(object):
    def arrayPairSum(self, nums):
        n = len(nums)//2
        new_num = sorted(nums)
        maxi = 0
        for i in range(n):
            maxi += min(new_num[:2])
            del new_num[:2]
        return maxi
