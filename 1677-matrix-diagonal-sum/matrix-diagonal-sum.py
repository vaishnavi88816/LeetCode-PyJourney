class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        n = len(mat)
        total = 0
        
        for i in range(n):
            # Add primary diagonal element (top-left to bottom-right)
            total += mat[i][i]
            # Add secondary diagonal element (top-right to bottom-left)
            total += mat[i][n - 1 - i]
            
        # Subtract the center element once if n is odd (since it was added twice)
        if n % 2 == 1:
            total -= mat[n // 2][n // 2]
            
        return total
