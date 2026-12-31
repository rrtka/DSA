class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n=len(edges)
        l=[]
        for i in edges:
            l.append(i[0])
            l.append(i[1])
        for i in l:
            if l.count(i)==n:
                return i

            