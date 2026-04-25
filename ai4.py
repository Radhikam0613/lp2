def safe(b, r, c, n):
    for i in range(r): # Check same column (above rows only)
        if b[i][c]: return False

    i, j = r-1, c-1 # Check upper-left diagonal
    while i >= 0 and j >= 0:
        if b[i][j]: return False
        i -= 1; j -= 1

    i, j = r-1, c+1 # Check upper-right diagonal
    while i >= 0 and j < n:
        if b[i][j]: return False
        i -= 1; j += 1

    return True

def solve(b, r, n):
    if r == n: return True # Base case: all queens are placed

    for c in range(n): # Try placing queen in all columns of current row
        if safe(b, r, c, n):
            b[r][c] = 1  # place queen
            if solve(b, r+1, n): return True # Recur for next row 
            b[r][c] = 0 # Backtrack if not successful

    return False

n = 4
board = [[0]*n for _ in range(n)] # Initialize board with 0s

if solve(board, 0, n):
    for row in board:
        print(row)
else:
    print("No solution")