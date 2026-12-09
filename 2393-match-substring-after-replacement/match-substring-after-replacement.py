class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        cr=set()
        for old, new in mappings:
            cr.add((old,new))

        n=len(s)
        m=len(sub)
        for i in range(n-m+1):
            match=True
            for j in range(m):
                a=sub[j]
                b=s[i+j]
                if a!=b and (a,b) not in cr:
                    match=False
                    break
            if match:
                return True
        return False