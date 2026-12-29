class Solution:
    def maxArea(self, height: list[int]) -> int:
        left =0
        right = len(height) - 1
        maxArea = 0
        while(left < right):
            width = right -left
            heights = min(height[right], height[left])
            
            #save the best area 
            if(width*heights> maxArea):
                maxArea = width*heights

            #move from the smaller height keeping the bigger one
            if(height[right] >= height[left]):
                left = left + 1
            else:
                right = right - 1
        return maxArea
