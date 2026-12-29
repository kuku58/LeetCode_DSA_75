class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        i = 0
        operations =0
        #sort the list two use two pointer method going left and right
        nums.sort()
        left = 0
        right = len(nums)-1

        #loop as long as the two pointers dont cross
        while(left < right):
            #find sum
            sums = nums[left] + nums[right]
            if(sums==k):
                 #skip both numbers used
                left = left + 1
                right = right - 1
                operations +=1

            #move the pointers 
            elif(sums < k):
                left = left + 1
            else:
                right = right - 1
        return operations
