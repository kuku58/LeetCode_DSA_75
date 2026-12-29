class Solution(object):
    def findTheWinner(self, n, k):
    
        winner = 0  
        for i in range(2, n + 1):
            winner = (winner + k) % i
            print(winner)
        return winner + 1
