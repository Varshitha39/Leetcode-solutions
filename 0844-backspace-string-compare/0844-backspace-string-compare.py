class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        res=[]
        stack=[]
        for char in s:
            if char=="#":
                if stack:
                    stack.pop()
            else:
                stack.append(char)
        for char in t:
            if char=="#":
                if res:
                    res.pop()
            else:
                res.append(char)
        return stack==res