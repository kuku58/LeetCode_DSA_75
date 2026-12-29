from collections import Counter
class Solution(object):
    def topKFrequent(self, nums, k):
        c = Counter(nums)
        unique =[]
        for element in c.most_common(k):
            unique.append(element[0])
        return unique
