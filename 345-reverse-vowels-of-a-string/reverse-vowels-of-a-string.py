class Solution:
    def reverseVowels(self, s: str) -> str:
        wordArray = list(s)
        vowels = ['a', 'e', 'i', 'o', 'u' ]
        vowelsInWord = []
        reverse =''
       
       # add the vowels in the word 
        for char in wordArray:
            if(char.lower() in vowels):
                vowelsInWord.append(char)
       
       # reverse the vowels in the word
        for char in wordArray:
            # if vowel replace it with the last char in vowelsInWord to reverse it and pop it
            if(char.lower() in vowels):
               reverse = reverse +  vowelsInWord[len(vowelsInWord)-1]
               vowelsInWord.pop()
            else:
                reverse= reverse + char
        return reverse




        