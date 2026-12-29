class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        answer = []
        onlyNum1 = set(nums1) - set(nums2) # this calculates difference 
        onlyNum2 = set(nums2) - set(nums1)
        answer.append(list(onlyNum1))
        answer.append(list(onlyNum2))
        return answer
