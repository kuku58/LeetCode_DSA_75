class Solution(object):
    def strStr(self, haystack, needle):
      length = len(needle)
      limit = len(haystack) - length
      for i in range(limit + 1):
        if(haystack[i:i+length] == needle):
            return i
      return -1
