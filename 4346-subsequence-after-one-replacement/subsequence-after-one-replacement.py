class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n,m=len(s),len(t)
        l=[m]*n
        r=[-1]*n
        j=0
        for i in range(n):
            while j<m and t[j]!=s[i]:
                j+=1
            l[i]=j
            if j<m:
                j+=1
        j=m-1
        for i in range(n-1,-1,-1):
            while j>=0 and t[j]!=s[i]:
                j-=1
            r[i]=j
            if j>=0:
                j-=1
        if l[n-1]<m:
            return True
        for i in range(n):
            prev=l[i-1] if i>0 else -1
            nxt=r[i+1] if i<n-1 else m
            if prev+1<nxt:
                return True
        return False