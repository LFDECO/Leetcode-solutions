class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        intervals=[]
        for i,v in enumerate(lights):
            if v:
                intervals.append((max(0,i-v),min(n-1,i+v)))
        intervals.sort()
        merged=[]
        for l,r in intervals:
            if not merged or l>merged[-1][1]+1:
                merged.append([l,r])
            else:
                merged[-1][1] = max(merged[-1][1],r)
        ans = 0
        prev = -1
        for l,r in merged:
            gap=l-prev-1
            ans+=(gap+2)//3
            prev=r
        gap = n - prev - 1
        ans += (gap + 2)//3
        return ans
