from collections import Counter
class Solution(object):
    def majorityElement(self, nums):
        c = Counter(nums)
        n = len(nums)
        majority = []
        for key, values in c.items():
            if values > (n/3):
                majority.append(key)
        return majority
