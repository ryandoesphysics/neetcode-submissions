class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # search for the last column
        # if target within 2 maxes
        # search for the row with the larger max
        s = []
        for i in range(len(matrix)):
            s = matrix[i]
            l, r = 0, len(s) - 1
            while l <= r:
                mid = (l + r)//2
                if target == s[mid]:
                    return True
                elif target > s[mid]:
                    l = mid + 1
                else:
                    r = mid - 1
        return False
        l, r = 0, len(s) - 1
        while l <= r:
            mid = (l + r)//2
            if target == s[mid]:
                return True
            elif target > s[mid]:
                l = mid + 1
            else:
                r = mid - 1
        
        
            
            
        
        print(row_i)
        
        # we are calling the final element of each row
        # but if we are here that means the previous binary search failed
        # so target won't have equality with each call
        # this finds the row in which target exists
        
        #print(row_index)
        
        left, right = 0, len(matrix[row_i]) - 1
        print(matrix[row_i])
        while l <= r:
            m = (l + r)//2
            if target == matrix[row_i][m]:
                return True
            elif target > matrix[row_i][m]:
                l = m + 1
            else:
                r = m - 1
        
        return False
        




