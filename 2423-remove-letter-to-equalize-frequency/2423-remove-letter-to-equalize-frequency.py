class Solution:
    def equalFrequency(self, word: str) -> bool:
        for i in range(len(word)):
            l1=list(word)
            l1.pop(i)
            freq = Counter(l1)
            if len(set(freq.values())) == 1:
                return True
        return False
        #     if word.count(i)>1:
        #         l1.append(i)
        # if len(set(l1))==1:
        #     return True
        # else:
        #     return False             

        
        
                        