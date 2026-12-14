class Solution(object):
    def validStrings(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res=[]
        def fun(n,s=""):
            if len(s)==n:
                res.append(s)
                return
            if s=="" or s[-1]!="0":
                fun(n,s+"0")
            fun(n,s+"1")
        fun(n)
        return res
