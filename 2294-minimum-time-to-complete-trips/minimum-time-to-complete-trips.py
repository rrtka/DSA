class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        start=1
        stop=min(time)*totalTrips
        m=float('inf')
        while start<=stop:
            mid=(start+stop)//2
            s=0
            for i in time:
                s+=mid//i
            if s<totalTrips:
                start=mid+1
            else:
                m=min(m,mid)
                stop=mid-1
        return m

