class Solution(object):
    def findSmallestSetOfVertices(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        ind=[0]*(n)
        for u,v in edges:
            ind[v]+=1
        res=[]
        for i in range(n):
            if ind[i]==0:
                res.append(i)
        return res