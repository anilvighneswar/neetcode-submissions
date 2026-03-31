from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        hhs = defaultdict(set)
        vhs = defaultdict(set)
        sqhs = defaultdict(set)
        for r in range(0,9):
            for c in range(0,9):
                if board[r][c]==".":
                    continue
                if (board[r][c] in hhs[r] or
                    board[r][c] in vhs[c] or 
                    board[r][c] in sqhs[(r//3,c//3)]):
                    return False
                hhs[r].add(board[r][c])
                vhs[c].add(board[r][c])
                sqhs[r//3,c//3].add(board[r][c])
        return True