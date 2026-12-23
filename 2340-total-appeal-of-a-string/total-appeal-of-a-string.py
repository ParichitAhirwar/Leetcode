class Solution:
    def appealSum(self, s: str) -> int:
        n=len(s)
        l=[-1]*26
        ans=0
        for i,ch in enumerate(s):
            idx=ord(ch)-ord('a')
            ans+=(i-l[idx])*(n-i)
            l[idx]=i
        return ans