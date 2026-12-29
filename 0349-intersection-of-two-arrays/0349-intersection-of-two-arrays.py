class Solution(object):
    def intersection(self, nums1, nums2):
        set_num1 = set(nums1)
        set_num2 = set(nums2)
        return list(set_num1.intersection(set_num2))
