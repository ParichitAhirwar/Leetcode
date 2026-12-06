class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        g=defaultdict(list)
        d=defaultdict(int)

        for u,v in pairs:
            g[u].append(v)
            d[u]+=1
            d[v]-=1

        start=pairs[0][0]
        for node in d:
            if d[node]==1:
                start=node
                break
        st=[start]
        res=[]
        while st:
            node=st[-1]
            if g[node]:
                nn=g[node].pop()
                st.append(nn)
            else:
                res.append(st.pop())
        res.reverse()
        return [[res[i],res[i+1]]
                for i in range(len(res)-1)]