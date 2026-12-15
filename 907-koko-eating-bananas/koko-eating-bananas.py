class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        start=1
        m=float('inf')
        stop=max(piles)
        while start<=stop:
            mid=(start+stop)//2
            s=0
            for i in piles:
                s+=math.ceil(i / mid)
            if s>h:
                start=mid+1
            else:
                m=min(m,mid)
                stop=mid-1
        return m
