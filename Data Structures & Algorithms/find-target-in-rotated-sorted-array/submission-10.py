class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r)//2
            if target == nums[mid]:
                return mid

            if nums[l] <= nums[mid]:
                # on the first iteration, if target is smaller than the smallest to the left,
                # or target is larger than nums mid, so
                # look to the right
                # we need neither to be true to look to the left
                if nums[l] > target or target > nums[mid]:
                    l = mid + 1
                else:
                    r = mid - 1
            else:
                # on the first iteration, nums[mid] is in the rotated part of the array
                # we only look to the left if, target > nums[r] or target < nums[mid]
                if target > nums[r] or target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1 
        return -1

# given any value in the list, x
# if target < x, 1. either its to the left, or either its rotated
# if target > x, to the right