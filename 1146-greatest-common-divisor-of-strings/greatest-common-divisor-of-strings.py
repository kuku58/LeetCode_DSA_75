class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        #find max and min length
        minLen = min(len(str1), len(str2))
        maxLen = max(len(str1), len(str2))
        
        value =""

        # to Not pass the index of the smaller string loop until minLen
        for i in range(1, minLen+1):

            #repeat the the letter until match
            if(str1 == (str1[:i] * (len(str1)//i)) and str2 == (str2[:i] * (len(str2)//i))):

                #if both strings match, we found our result.
                if(str1[:i] == str2[:i]):
                    value = str1[:i]

                
            
        return value
       

    
                




        