class Solution:
    def reverseWords(self, s: str) -> str:
        #change to array
        toArray = s.strip().split(" ")
        reverse = ' '


        # loop through the array and if it is not empty(indicating white space), add it
        for i in range(len(toArray)):
            if(toArray[len(toArray) -1 - i] !="" ):
                reverse += toArray[len(toArray) -1 - i] + " "

             

        return reverse.strip()
