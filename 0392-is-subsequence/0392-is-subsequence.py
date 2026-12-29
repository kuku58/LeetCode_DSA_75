class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        #pointer of s and t
        sp=0
        tp = 0
        
        #the s pointer only increase if it is found in t
        while(tp < len(t) and sp < len(s)):
            if(t[tp] == s[sp]):
                sp+=1
                tp+=1
            else:
                tp+=1

        #if the s pointer is equal to the length of string s, then return true   
        if(sp==len(s)):
            return True
        else:
            return False
