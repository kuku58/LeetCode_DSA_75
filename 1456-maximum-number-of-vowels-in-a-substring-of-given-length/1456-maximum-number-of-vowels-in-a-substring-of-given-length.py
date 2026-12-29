class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        isVowel = "aeiou" #to make comparsion with vowel easy
        numVowels = 0
        left = 0
        best =0

        for right, char in enumerate(s):
            if(char in isVowel):
                numVowels+=1 # if it is vowel, count it
            if((right-left)+1 == k): # if reached the maximum substring length, calculate best 
                best = max(numVowels, best)
                if(s[left] in isVowel):# if the element that is going to be out of the window is vowel decrease number of vowels by one
                    numVowels-=1
                left+=1 #move the window by one to the left
        return best
