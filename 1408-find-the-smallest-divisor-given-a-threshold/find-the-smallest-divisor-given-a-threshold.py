class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        start=1
        stop=max(nums)
        m=float('inf')
        while start<=stop:
            mid=(start+stop)//2
            s=0
            for i in nums:
                s+=ceil(i/mid)
            if s>threshold:
                start=mid+1
            else:
                m=min(m,mid)
                stop=mid-1
        return m
            