from collections import Counter
class Solution(object):
    def minSteps(self, s, t):
        sc = Counter(s)
        tc = Counter(t)
        k = 0
        print(tc)
        print(sc)
        for key in sc.keys():
            if key not in tc.keys():
                k += sc[key]
            elif tc[key] < sc[key]:
                k += sc[key] - tc[key]
                
        return k
