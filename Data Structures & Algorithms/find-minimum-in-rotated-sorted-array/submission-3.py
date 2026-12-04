class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        mini = len(nums)
        n = nums[0]
        if n<nums[-1]:
            return n
        while l <= r:
            mid = (l + r)//2
            if nums[mid] < nums[mid-1]:
                return nums[mid]
            if nums[mid] < n:
                r = mid - 1
            else:
                l = mid + 1
        return nums[mid]

        ## left right pointers
        # if nums[mid] < the one to its left: return nums[mid]
        # if nums[mid] < first value: it cant be this value now because we checked it already, 
        # so it must be some value to the left
        # if not then, it must be to the right.