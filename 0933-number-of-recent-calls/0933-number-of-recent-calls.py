from collections import deque

class RecentCounter:
    def __init__(self):
        self.p = deque() # queue to save the valid t

    def ping(self, t: int) -> int:
        self.p.append(t) # append the new t               

        while self.p[0] < t - 3000:     # if it is not valid remove the first element
            self.p.popleft()

        return len(self.p)              

# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)
