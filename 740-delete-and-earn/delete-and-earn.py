class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        maxv=max(nums)
        fre=[0]*(1+maxv)
        for num in nums:
            fre[num]+=1
        prev2=0
        prev1=fre[1]
        for i in range(2,maxv+1):
            curr=max(prev1,prev2+fre[i]*i)
            prev2=prev1
            prev1=curr
        return prev1