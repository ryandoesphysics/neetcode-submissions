class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        mini = len(nums)
        if nums[0]<nums[-1]:
            return nums[0]
        while l <= r:
            mid = (l + r)//2
            if nums[mid] < nums[mid-1]:
                return nums[mid]
            if nums[mid] < nums[0]:
                r = mid - 1
            else:
                l = mid + 1
        return nums[mid]

        ## left right pointers
        # if nums[mid] < the one to its left: return nums[mid]
        # if nums[]