from collections import Counter
class Solution(object):
    def containsDuplicate(self, nums):
        c = Counter(nums)
        for values in c.values():
            if values > 1:
                return True
        return False
