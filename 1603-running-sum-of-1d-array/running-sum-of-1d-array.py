class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        s=0
        l=[]
        for i in range(len(nums)):
            s=s+nums[i]
            l.append(s)
        return l