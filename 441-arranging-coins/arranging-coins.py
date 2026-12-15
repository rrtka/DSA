class Solution:
    def arrangeCoins(self, n: int) -> int:
        c=0
        start=1
        stop=n
        while start<=stop:
            mid=start+(stop-start)//2
            if(mid*(mid+1))//2<=n:
                c=mid
                start=mid+1
            else:
                stop=mid-1
        return c