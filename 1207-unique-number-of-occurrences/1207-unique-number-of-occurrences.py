class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        seen ={}

        for nums in arr:
            seen[nums] = seen.get(nums, 0) + 1
        length = len(seen.values())
        unique = len(set(seen.values()))

        if(length== unique): # if there is repeated value the sent remove it decreseing its length
            return True
        else:
            return False
