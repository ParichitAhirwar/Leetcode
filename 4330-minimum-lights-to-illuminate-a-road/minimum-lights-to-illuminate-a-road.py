class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff=[0]*(n+1)
        for i,v in enumerate(lights):
            if v>0:
                l=max(0,i-v)
                r=min(n-1,i+v)
                diff[l]+=1
                diff[r+1]-=1
        visible=[False]*n
        coverage=0
        for i in range(n):
            coverage+=diff[i]
            visible[i]=coverage>0
        ans=0
        i=0
        while i<n:
            if visible[i]:
                i+=1
            else:
                ans+=1
                pos=min(i+1,n-1)
                r=min(n-1,pos+1)
                i=r+1
        return ans