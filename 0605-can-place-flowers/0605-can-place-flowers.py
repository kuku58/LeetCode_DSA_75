class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        #to count number of avalible space
        count = 0
      
        #if has only one empty space or one element and it is not occupied count it
        if(len(flowerbed) == 1 and flowerbed[0] != 1):
            count +=1
        else:  
            for i in range(len(flowerbed)):
                # if the space is not occupied 
                if(flowerbed[i] != 1):

                    # at the starting position, check if the next space is occupied and update space as occupied
                    if( i==0 and flowerbed[i + 1] ==0 ):
                        flowerbed[i] = 1
                        count+=1
                 

                    # at the end position, check if the previous space is not occupied and update space as occupied
                    elif(i==len(flowerbed)-1 and flowerbed[i - 1] ==0):
                        flowerbed[i] = 1
                        count+=1
                

                    
                    # at the middle position, check if the prev and next is occupied and update space as occupied
                    elif(flowerbed[i - 1] == 0 and flowerbed[i + 1] ==0 ):
                        flowerbed[i] = 1
                        count+=1
                       

            
        # if n is less that count, then there is enough space
        if(n <= count):
            return True
        else:
            return False
