class Solution:
    def secondHighest(self, s: str) -> int:
        m=-1
        sm=-1
        for i in s:
            if i.isdigit():
                n=int(i)
                if n>m:
                    sm=m
                    m=n
                elif n>sm and n!=m:
                    sm=n
        return sm

