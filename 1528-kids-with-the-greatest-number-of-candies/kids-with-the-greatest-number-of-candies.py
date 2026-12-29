class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        #create empty array to save the result
        boolArray =[]
        maxCandies = max(candies)
        
        #loop through the candies and compare
        for i in candies:
            if (i+extraCandies) >= maxCandies:
                boolArray.append(True)
            else:
                boolArray.append(False)
        return boolArray
        