class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        top, bottom = 0, rows - 1

        while top <= bottom:
            row = (top + bottom) // 2

            if target > matrix[row][-1]:
                # if it is greater than the end
                # then it must be below
                top = row + 1
            elif target < matrix[row][0]:
                # if it is less than the lowest in the row
                # then it is above
                bottom = row - 1
            else:
                # it is within this row
                break
        
        if not (top <= bottom):
            # means we couldn't find 
            # a row that it fits
            return False
        
    
        # row = (top + bottom) // 2

        l, r = 0, cols - 1

        while l <= r:
            m = (l + r) // 2
            
            if target < matrix[row][m]:
                r = m - 1
            elif target > matrix[row][m]:
                l = m + 1
            else:
                return True

        return False 