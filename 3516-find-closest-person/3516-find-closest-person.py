class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        distance1= abs(x-z)
        distance2= abs(y-z)
        if distance2>distance1:
            return 1
        elif distance1>distance2:
            return 2
        else:
            return 0


result=Solution()
print(result.findClosest(2,7,4))
