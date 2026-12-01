import math
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if target not in nums:
            return -1
        mid = len(nums)//2
        # 6 -> 3 [0,1,2] [3,4,5]
        # 5 -> 2 [0,1] [2,3,4]
        factor = 2
        while True:
            if target < nums[mid]:
                mid -= mid//factor if mid//factor else 1
            elif target > nums[mid]:
                mid += mid//factor if mid//factor else 1
            else:
                return mid
            
            factor *= 2

            

            

