class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        seen = {}  # to store the elemts at each row and their count if there are duplicates 
        n = len(grid)
        count = 0
       

        for row in range(n): # add each row in the seen dict
            rows = tuple(grid[row])
            seen[rows] = seen.get(rows, 0) + 1
        for col in zip(*grid): # this gives as the columns by transposing
            if col in seen: # if the col is in seen then there are equal pairs 
                count = count + seen.get(col) 
        return count
