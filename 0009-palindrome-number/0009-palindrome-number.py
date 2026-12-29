class Solution(object):
    def isPalindrome(self, x):
        my_num = str(x)
        reverse_num = my_num[::-1]
        if my_num == reverse_num:
            return True
        return False
