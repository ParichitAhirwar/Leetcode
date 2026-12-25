class Solution:
    def flipLights(self, n: int, p: int) -> int:
        n=min(n,6)
        c={"1"*n}
        for _ in range(p):
            ns=set()
            for s in c:
                for b in range(4):
                    t=list(s)
                    for i in range(n):
                        flip=(b==0 or(b==1 and (i+1) % 2==0)or(b==2 and (i+1) % 2==1)or(b==3 and (i+1) % 3==1))
                        if flip:
                            t[i]='0' if t[i]=='1' else '1'
                    ns.add(''.join(t))
            c=ns
        return len(c)