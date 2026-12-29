class Solution(object):
    def isCovered(self, ranges, left, right):
       
       myset = set()
       for interval in ranges:
        for i in range(interval[0], interval[1]+1):
            myset.add(i)
       
       for i in range(left, right+1):
        if i not in myset:
            return False
            
       return True
