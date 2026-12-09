import math
class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        
        t = math.ceil(len(b)/len(a))

        if b in (a*t):
            return t
        if b in (a*(t+1)):
            return t+1
        return -1