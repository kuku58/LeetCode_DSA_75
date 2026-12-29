class Solution(object):
    def reverseString(self, s):
        n = len(s) - 1
        for i in range(len(s)):
            if i >= n-i:
                break
            temp = s[i]
            s[i] = s[n-i]
            s[n-i] = temp
        return s
