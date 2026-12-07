class Solution(object):
    def rotate(self, nums, k):
        k=k%len(nums)
        nums.reverse()
        l=0
        r=k-1
        while l<r:
            nums[l]=nums[l]^nums[r]
            nums[r]=nums[l]^nums[r]
            nums[l]=nums[l]^nums[r]
            l+=1
            r-=1
        l=k
        r=len(nums)-1
        while l<r:
            nums[l]=nums[l]^nums[r]
            nums[r]=nums[l]^nums[r]
            nums[l]=nums[l]^nums[r]
            l+=1
            r-=1
        return nums
