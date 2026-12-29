import re
class Solution(object):

    def isPalindrome(self, s):
        words = re.sub(r'[^a-zA-Z0-9]', '', s)
        if words.lower() == words[::-1].lower():
            return True
        return False
