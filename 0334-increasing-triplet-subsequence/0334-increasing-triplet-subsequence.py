class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:
        res = [nums[0]]


        #find the smallers and middle
        for i in range(1, len(nums)):
            x = nums[i]

            if len(res) == 1:
                if x <= res[0]:
                    res[0] = x          
                else:
                    res.append(x)      
            else:  
                if x <= res[0]:
                    res[0] = x          
                elif x <= res[1]:
                    res[1] = x         
                else:
                    return True         
        return False
