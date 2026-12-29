from collections import deque
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        r = deque() # for radient 
        d = deque() # for dire
        n = len(senate)

        for index, char in enumerate(senate): #put the positions of the senate in there prespective queue
            if char == "R":
                r.append(index)
            else:
                d.append(index)
      
        
        while(len(r)!= 0 and len(d) !=0 ): # the one who comes early in the position deletes the other
            if(r[0] < d[0]):
                d.popleft()
                value = r.popleft()
                r.append(value + n)
            else:
                r.popleft()
                value = d.popleft()
                d.append(value + n)
        print(r, d)
        
        if len(r) > len(d): # compare and return 
            return "Radiant"
        else:
            return "Dire"
