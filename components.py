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


def apply_move(board,x,y,col):

	board[y][x] = col
	enemy_col = ["Light", "Dark "][col=="Light"]
	for dx in range(-1,2):
		for dy in range(-1,2):
			if dx == dy == 0:
				continue

			if is_valid_line(board,x,y,dx,dy,col,enemy_col):
				apply_line(board,x,y,dx,dy,col)

def eval_board(board):
	l,d = 0,0
	for row in board:
		for cell in row:
			if cell == "Dark ":
				d += 1
			elif cell == "Light":
				l += 1

	return l,d


def game_over_msg(board):
	light_counters,dark_counters = eval_board(board)

	if dark_counters == light_counters:
		return f"Draw! dark counters: {dark_counters}, light counters: {light_counters}"
	if dark_counters > light_counters:
		return f"Dark wins! dark counters: {dark_counters}, light counters: {light_counters}"
	return f"Light wins! dark counters: {dark_counters}, light counters: {light_counters}"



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




def copy_board(board):
	return [row[:] for row in board]


def best_human_move(board):
	
	best_x, best_y = 0,0
	size = len(board)
	bestadv = -(size*size) # theoretically worst eval
	for i in range(size):
		for j in range(size):
			if legal_move("Light",i,j,board):
				temp_board = copy_board(board)
				apply_move(temp_board,i,j,"Light")
				l,d = eval_board(temp_board)
				if l - d > bestadv:
					bestadv = l - d
					best_x,best_y = i,j
	apply_move(board,best_x,best_y,"Light")



def cpu_move(board,depth):
	if depth <= 0:
		l,d = eval_board(board)
		return l-d
	size = len(board)
	best_eval = -(size*size)
	best_x, best_y = 0,0
	for i in range(size):
		for j in range(size):
			if legal_move("Dark ",i,j,board):
				temp_board = copy_board(board)
				apply_move(temp_board,i,j,"Dark ")
				best_human_move(temp_board)
				eval_c = cpu_move(temp_board,depth-1)
				if abs(eval_c-1) < abs(best_eval-1):
					if best_eval > 0 and eval_c < 0: # give the smallest positive, and minimise loss if there is no positive
						continue
					best_eval = eval_c
					best_x,best_y = i,j

	if depth == 2:
		apply_move(board,best_x,best_y, "Dark ")

	return best_eval




def legal_move_exists(board,col):
	size = len(board)

	for i in range(size):
		for j in range(size):
			if legal_move(col,i,j,board):
				return True

	return False
