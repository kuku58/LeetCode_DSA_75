from collections import Counter
class Solution(object):
    def majorityElement(self, nums):
        c = Counter(nums)
        n = len(nums)
        for key, values in c.items():
            if values > (n/2):
                return key
