class Solution(object):
    def findJudge(self, n, trust):
        """
        :type n: int
        :type trust: List[List[int]]
        :rtype: int
        """
        """count=[0]*(n+1)
        for u,v in trust:
            count[u]-=1
            count[v]+=1
        for i in range(1,n+1):
            if count[i]==n-1:
                return i
        return -1"""
        ind=[0]*(n+1)
        out=[0]*(n+1)
        for u,v in trust:
            out[u]+=1
            ind[v]+=1
        for i in range(1,n+1):
            if ind[i]==n-1 and out[i]==0:
                return i
        return -1