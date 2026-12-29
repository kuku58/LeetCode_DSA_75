class Solution:
    #create a function to find the next in an array   
    def nexts(self, index, chars):
        if((index+ 1)== len(chars)):
            return None
        else:
            return chars[index+1]

 
    def compress(self, chars: list[str]) -> int:

        s =''
        count = 1
        now = chars[0]
        i = 0

        #while it does not reach the end of the array loop
        while(now !=None):
            myNext = self.nexts(i, chars)
            
            #compare the now with the next for duplicates 
            if(myNext == now):
                count = count + 1
            else:
                if(count == 1):
                    s = s+ str(now)
                else:
                    s = s + str(now) + str(count)
                count = 1
            now = myNext
            i = i + 1
        print(s)
        
        #modify the array in place
        i=0
        for char in s:
            chars[i] = char
            i = i + 1
        #delete the remaing space not required
        del chars[len(s):len(chars)]
