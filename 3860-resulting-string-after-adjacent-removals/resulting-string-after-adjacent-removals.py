class Solution:
    def resultingString(self, s: str) -> str:
        st=[]
        for c in s:
            if st:
                diff=abs(ord(st[-1])-ord(c))
                if diff==1 or diff==25:
                    st.pop()
                    continue
            st.append(c)
        return ''.join(st)