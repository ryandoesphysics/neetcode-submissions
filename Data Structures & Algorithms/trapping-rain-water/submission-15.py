class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height)<3:
            return 0
        # initialises the start and ending indices by checking monotonicity
        start, end = 0, len(height) - 1
        while start < end:
            if height[start + 1] < height[start]:
                break
            start += 1
        
        while start < end:
            if height[end - 1] < height[end]:
                break
            end -= 1
        
        
        area = 0
        l, r = start, start + 1
        
        ## from left, find taller or equal
        ## if you cant find taller or equal, go from right
        while l < r <= end:
            if height[r]<height[l]:
                r += 1
            else:
                #w = r - l
                area += height[l]*(r-l) - sum(height[l:r]) #2*2 - 2
                l = r
                r = l + 1
                
        
        # we should've come out of the previous two pointer scenario with 
        # r = end, l = previous tallest
        left, right = end - 1, end
        while l <= left < right:
            
            # set left pointer to the highest or equal as right
            if height[left]<height[right]:
                left -= 1
            else:
                w = right - left
                area += height[right]*(right - left) - sum(height[left+1:right+1])
                right = left
                left = right - 1
                
        return area 
        
        
