class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows, cols = len(matrix), len(matrix[0])
        
        # 1. Check if the first row or first column originally has any zeroes
        first_row_zero = any(matrix[0][c] == 0 for c in range(cols))
        first_col_zero = any(matrix[r][0] == 0 for r in range(rows))
        
        # 2. Use the first row and column as markers for the rest of the matrix
        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    matrix[0][c] = 0
                    
        # 3. Set inner matrix cells to 0 based on the markers
        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0
                    
        # 4. Zero out the first row and first column if needed
        if first_row_zero:
            for c in range(cols):
                matrix[0][c] = 0
                
        if first_col_zero:
            for r in range(rows):
                matrix[r][0] = 0
