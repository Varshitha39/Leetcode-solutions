class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        res=""
        for i in range(len(s)):
            if s[i].isdigit():
                ch=chr(ord(s[i-1])+int(s[i]))
                res+=ch
            else:
                res+=s[i]
        return res
        