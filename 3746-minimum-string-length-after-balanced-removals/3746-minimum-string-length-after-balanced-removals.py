class Solution:
    def minLengthAfterRemovals(self, s: str) -> int:
        if s.count('a')==s.count('b'):
            return 0
        else:
            return abs(s.count('a')-s.count('b'))    

        
        