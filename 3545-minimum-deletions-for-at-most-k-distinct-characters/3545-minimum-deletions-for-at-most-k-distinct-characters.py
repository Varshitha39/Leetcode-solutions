class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        b=[0]*26
        res=[]
        for i in s:
            b[ord(i) - ord('a')] += 1
        for i in b:
            if i>0:
                res.append(i)
        res.sort()
        d=len(res)-k
        if d<=0:
            return 0
        ans=0
        for i in range(d):
            ans+=res[i]
        return ans

