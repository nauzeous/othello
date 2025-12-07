def initialise_board(size=8):
	board = [["None " for i in range(size)] for j in range(size)]
	middle = size//2 - 1 # not sure how middle is defined for odd size
	board[middle][middle] = "Light"
	board[middle][middle+1] = "Dark "
	board[middle+1][middle] = "Dark "
	board[middle+1][middle+1] = "Light"

	return board 

def print_board(board):
	for row in board:
		print(*row)


def inside(size,x,y):
	return 0 <= x < size and 0 <= y < size

def is_valid_line(board,x,y,dx,dy,col,enemy_col):

	size = len(board)

	num_counters = 0
	while True:
		num_counters += 1
		x += dx
		y += dy

		if not inside(size,x,y):
			return False

		if board[y][x] == col and num_counters > 1:
			return True

		if board[y][x] != enemy_col:
			return False

		
def apply_line(board,x,y,dx,dy,col):
	x += dx
	y += dy
	while board[y][x] != col:
		board[y][x] = col
		x += dx 
		y += dy
	return board


def legal_move(col,x,y,board):

	enemy_col = ["Light", "Dark "][col=="Light"]
	size = len(board)
	if board[y][x] != "None ": return False

	#check each direction
	for dx in range(-1,2):
		for dy in range(-1,2):
			if dx == dy == 0:
				continue

			if is_valid_line(board,x,y,dx,dy,col,enemy_col):
				return True
			
	return False

def legal_move_exists(board,col):
	size = len(board)

	for i in range(size):
		for j in range(size):
			if legal_move(col,i,j,board):
				return True

	return False
