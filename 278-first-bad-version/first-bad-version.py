# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        start=1
        stop=n
        m=float('inf')
        while start<=stop:
            mid=(start+stop)//2
            r=isBadVersion(mid)
            if r:
                stop=mid-1
                m=min(m,mid)
            else:
                start=mid+1
        return m