class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        nums1.extend(nums2)
        sort = sorted(nums1)

        size = len(nums1)
        if size%2==0:
            mediumAt = (size//2)-1
            return (sort[mediumAt] + sort[mediumAt + 1])/2
        else:
            mediumAt= size//2
            return sort[mediumAt]
