class Solution:
    def tictactoe(self, moves: list[list[int]]) -> str:
       
        rows = [0] * 3
        cols = [0] * 3
        diag = 0
        anti_diag = 0
        
        player = 1  # 1 for Player A, -1 for Player B
        
        for r, c in moves:
            rows[r] += player
            cols[c] += player
            
            if r == c:
                diag += player
            if r + c == 2:
                anti_diag += player
                
            if abs(rows[r]) == 3 or abs(cols[c]) == 3 or abs(diag) == 3 or abs(anti_diag) == 3:
                return "A" if player == 1 else "B"
                
            player *= -1  # Switch turns
            
        return "Draw" if len(moves) == 9 else "Pending"
