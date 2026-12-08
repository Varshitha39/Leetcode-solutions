class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        b=[0]*3
        for i in nums:
            b[i]+=1
        index=0
        for i in range(0,len(b)):
            while(b[i]>0):
                nums[index]=i
                index+=1
                b[i]-=1
        