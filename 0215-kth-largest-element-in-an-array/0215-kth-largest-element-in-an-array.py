import heapq as h
class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        s=[]
        for i in nums:
            h.heappush(s,i)
            if len(s)>k:
                h.heappop(s)
        return s[0]
        