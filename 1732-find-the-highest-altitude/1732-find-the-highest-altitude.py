class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        highest = 0
        sums =0 

        for num in gain:
            sums = sums + num # find their cumulative sum
            if(sums > highest):
                highest = sums #update highest if sums is greater 
        return highest
