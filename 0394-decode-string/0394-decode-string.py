class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        num=0
        curr=""
        for i in s:
            if i.isdigit():
                num=num*10+int(i)
            elif i=='[':
                stack.append((curr,num))
                num=0
                curr=""
            elif i==']':
                prev,k=stack.pop()
                curr=prev+curr*k
            else:
                curr+=i
        return curr