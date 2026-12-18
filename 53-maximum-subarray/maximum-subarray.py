class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        m=nums[0]
        cur=nums[0]
        for i in range(1,len(nums)):
            cur=max(nums[i],cur+nums[i])
            m=max(cur,m)
        return m