# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        start=0
        stop=n
        while start<=stop:
            mid=(start+stop)//2
            r=guess(mid)
            if r==0:
                return mid
            elif r==-1:
                stop=mid-1
            else:
                start=mid+1
        return mid