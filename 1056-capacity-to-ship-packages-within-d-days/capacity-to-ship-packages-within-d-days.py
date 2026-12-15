class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        start=max(weights)
        stop=sum(weights)
        m=float('inf')
        while start<=stop:
            mid=(start+stop)//2
            capacity=0
            mindays=1
            for weight in weights:
                if capacity+weight>mid:
                    mindays+=1
                    capacity=0
                capacity+=weight
            if mindays>days:
                start=mid+1
            else:
                m=min(m,mid)
                stop=mid-1
        return m