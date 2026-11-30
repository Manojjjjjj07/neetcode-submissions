class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows, cols, sqs = defaultdict(set), defaultdict(set), defaultdict(set)

        for row in range(9):
            for col in range(9):
                current = board[row][col]
                if current == ".":
                    continue
                if current in rows[row] or current in cols[col] or current in sqs[row//3, col//3]:
                    return False
                
                rows[row].add(current)
                cols[col].add(current)
                sqs[row//3,col//3].add(current)
        
        return True

        