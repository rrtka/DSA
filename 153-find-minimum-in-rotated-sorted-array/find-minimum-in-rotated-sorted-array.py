class Solution:
    def findMin(self, nums: list[int]) -> int:
        l=0
        r=len(nums)-1
        m=float('inf')
        while l<=r:
            mid=(l+r)//2
            if nums[mid]<=nums[r]:
                m=min(m,nums[mid])
                r=mid-1
            else:
                l=mid+1
        return m
