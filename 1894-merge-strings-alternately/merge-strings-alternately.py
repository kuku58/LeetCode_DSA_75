class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        minLen = min(len(word1), len(word2))
        word1Array = list(word1)


        for i in range(minLen):
            #find the odd, all the letters of word2 in the range are at odd index
            oddIndex = 2*i +1
            
            #insert by slicing the word2 string
            word1Array.insert(oddIndex, word2[i: i+1])
        

        #if word2 length in greater than word1

        if(word2[minLen:]):
            word1Array.append(word2[minLen:])
        

        #change back to string
        return "".join(word1Array)

       

        