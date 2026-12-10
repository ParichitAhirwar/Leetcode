class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp={num:i for i,num in enumerate(nums)}
        for old,new in operations:
            idx=mp[old]
            nums[idx]=new
            del mp[old]
            mp[new]=idx
        return nums