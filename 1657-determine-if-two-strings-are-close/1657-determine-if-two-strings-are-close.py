class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        count1 = {}
        count2 = {}
        seen = set()
        seen.update(word1)

        if(len(word1)!= len(word2)): # if the length of the strings is not equal return false
            return False
        for i in range(len(word1)): # add to dict their respective count of letters
            count1[word1[i]] = count1.get(word1[i], 0) + 1
            count2[word2[i]] = count2.get(word2[i], 0) + 1

            if word2[i] not in seen: # if the letters does not match
                return False
        
        if(sorted(count1.values()) == sorted(count2.values())): # if the number of repatation of character is same
            return True
        else:
            return False
