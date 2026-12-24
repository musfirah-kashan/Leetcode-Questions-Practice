class Solution:
    def countPoints(self, points: List[List[int]], queries: List[List[int]]) -> List[int]:
        answer=[]
        for q in queries:
            count=0
            xcenter=q[0]
            ycenter=q[1]
            radius=q[2]
            for p in points:
                x=p[0]
                y=p[1]

                dx=x-xcenter
                dy=y-ycenter
                dis_sq=dx*dx+dy*dy
                rad_sq= radius*radius
                if dis_sq<=rad_sq:
                    count+=1
            answer.append(count)
        return answer                

     