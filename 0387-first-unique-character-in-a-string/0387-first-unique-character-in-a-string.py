from collections import Counter
class Solution(object):
    def firstUniqChar(self, s):
        c = Counter(s)
        for index, letter in enumerate(s):
            if c[letter] == 1:
                return index
        return -1
