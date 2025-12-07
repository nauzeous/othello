from components import *



def cli_coords_input():
	print("enter coordinates separated by a space")
	print("eg: 4 5")
	valid = False
	while not valid:
		try:
			coords = [int(i) for i in input().split(" ")]
		except:
			print("invalid input")
			continue
		if len(coords) != 2:
			continue
		if 0 <= coords[0] < 8 and 0 <= coords[1] < 8:
			valid = True
			break

	return coords 
						


def simple_game_loop():
	print("welcome to Othello!")

	size = 8
	board = initialise_board(size)
	light_moves = 60
	dark_moves = 60

	light_move = False # gets flipped before each move, so light starts
	game_running = True

	no_legal_moves = 0

	while game_running:
		light_move = not light_move
		print_board(board)
		colour = ["Dark ","Light"][light_move]
		enemy_col = ["Dark ","Light"][light_move-1]

		print(f'current player: {colour}')
		possible_move = legal_move_exists(board,colour)

		print(possible_move)
		if not possible_move:
			no_legal_moves += 1
			# reaches 2 if both players cant move 
			if no_legal_moves == 2:
				game_running = False
			continue
		no_legal_moves = 0

		while True: 
			coords = cli_coords_input()
			x,y = coords
			if legal_move(colour,x,y,board):
				board[y][x] = colour

				for dx in range(-1,2):
					for dy in range(-1,2):
						if dx == dy == 0:
							continue
						if is_valid_line(board,x,y,dx,dy,colour,enemy_col):
							print("line found", dx,dy)
							apply_line(board,x,y,dx,dy,colour)

				break

			print_board(board)

			print("not a legal move, enter a different pair of coordinates \n")


		if light_move:
			light_moves -= 1
		else:
			dark_moves -= 1

	light_counters = 0 
	dark_counters = 0

	for row in board:
		for cell in row:
			if cell == "None":
				continue
			if cell == "Dark":
				dark_counters += 1
			else:
				light_counters += 1

	if dark_counters == light_counters:
		print("Draw!")
	elif dark_counters > light_counters:
		print("Dark wins!") 
	else:
		print("Light wins!")

	print(f'light counters: {light_counters}, dark_counters: {dark_counters}')

if __name__ == "__main__":
	simple_game_loop()