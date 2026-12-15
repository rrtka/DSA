class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if num==1:
            return True
        start=2
        stop=num//2
        while start<=stop:
            mid=(start+stop)//2
            if mid*mid==num:
                return True
            elif mid*mid>num:
                stop=mid-1
            else:
                start=mid+1
        return False