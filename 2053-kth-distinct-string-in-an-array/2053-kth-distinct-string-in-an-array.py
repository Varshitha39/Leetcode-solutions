class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        freq={}
        for i in arr:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        count=0
        for i in arr:
            if freq[i] == 1:
                count += 1

                if count == k:
                    return i
        return ""