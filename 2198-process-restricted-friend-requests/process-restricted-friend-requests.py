class DSU:
    def __init__(self,n):
        self.parent=list(range(n))
        self.size=[1]*n

    def find(self,x):
        if self.parent[x]!=x:
            self.parent[x]=self.find(self.parent[x])
        return self.parent[x]

    def union(self,x,y):
        px=self.find(x)
        py=self.find(y)

        if px==py:
            return

        if self.size[px]<self.size[py]:
            px,py=py,px

        self.parent[py]=px
        self.size[px]+=self.size[py]

class Solution:
    def friendRequests(self,n,restrictions,requests):
        dsu=DSU(n)
        result=[]

        for u,v in requests:
            pu=dsu.find(u)
            pv=dsu.find(v)

            # Already in the same component
            if pu==pv:
                result.append(True)
                continue

            can_be_friends=True

            # Check all restrictions
            for x,y in restrictions:
                px=dsu.find(x)
                py=dsu.find(y)

                if(px==pu and py==pv) or \
                   (px==pv and py==pu):
                    can_be_friends=False
                    break

            if can_be_friends:
                dsu.union(pu,pv)
                result.append(True)
            else:
                result.append(False)

        return result
