class Solution(object):
    def isHappy(self, n):
        if n == 1:
            return True
        
        elif n == 4:
            return False
        
        
        sum = 0
        for i in range(len(str(n))):
            sum += (n%10)**2
            n = n//10
        n = sum
        return self.isHappy(n)
