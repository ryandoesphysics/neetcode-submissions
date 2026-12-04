class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        n_i = nums[0]
        n_f = nums[-1]

        if n_i == target:
            return 0

        if n_f == target:
            return len(nums) - 1
        
        min_index = -1 
        # find minimum
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] < nums[mid - 1]:
                min_index = mid
            if n_i >nums[mid]:
                r = mid -1
            else:
                l = mid + 1
        if min_index == -1:
            min_index = mid
        print(min_index)

        if target == nums[min_index]:
            return min_index

        if nums[min_index] < target < n_f:
            l, r = min_index + 1, len(nums) - 1
        else:
            l, r = 0, min_index - 1

        while l <= r:
            mid = (l + r)//2
            if target == nums[mid]:
                return mid
            elif target < nums[mid]:
                r = mid - 1
            else:
                l = mid + 1
        return -1

# given any value in the list, x
# if target < x, 1. either its to the left, or either its rotated
# if target > x, to the right