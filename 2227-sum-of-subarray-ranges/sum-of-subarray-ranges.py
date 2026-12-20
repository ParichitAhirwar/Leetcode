class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:

        def sumSubarrayMax(nums):
            n=len(nums)
            st=[]
            t=0
            for i in range(n+1):
                while st and (i==n or nums[st[-1]]<=nums[i]):
                    m=st.pop()
                    l=st[-1] if st else -1
                    r=i
                    t+=nums[m]*(m-l)*(r-m)
                if i<n:
                    st.append(i)
            return t

        def sumSubarrayMin(nums):
            n=len(nums)
            st=[]
            t=0
            for i in range(n+1):
                while st and (i==n or nums[st[-1]]>=nums[i]):
                    m=st.pop()
                    l=st[-1] if st else -1
                    r=i
                    t+=nums[m]*(m-l)*(r-m)
                if i<n:
                    st.append(i)
            return t

        return sumSubarrayMax(nums)-sumSubarrayMin(nums)
