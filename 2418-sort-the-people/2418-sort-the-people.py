class Solution(object):
    def sortPeople(self, names, heights):
        
        for j in range(len(heights)):
            for i in range(len(heights)-1):
                if heights[i] < heights[i+1]:
                    temp = heights[i]
                    heights[i] = heights[i+1]
                    heights[i+1] = temp

                    name = names[i]
                    names[i] = names[i + 1]
                    names[i + 1] = name

        return names
