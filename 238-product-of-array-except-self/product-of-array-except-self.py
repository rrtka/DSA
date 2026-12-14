class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        l=[]
        r=[]
        lp=1
        rp=1
        for i in range(len(nums)):
            l.append(lp)
            lp*=nums[i]
        for i in range(len(nums)-1,-1,-1):
            r.append(rp)
            rp*=nums[i]
        r=r[::-1]
        for i in range(len(nums)):
            nums[i]=l[i]*r[i]
        return nums