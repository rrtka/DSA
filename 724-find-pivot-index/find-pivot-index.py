class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        lsum=0
        sum=0
        for i in nums:
            sum+=i
        for i in range(len(nums)):
            rs=sum-nums[i]-lsum
            if lsum==rs:
                return i
            lsum+=nums[i]
        return -1
        
        