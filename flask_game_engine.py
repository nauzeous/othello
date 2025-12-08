from flask import Flask, render_template, request, jsonify
from game_engine import *

app = Flask(__name__)

game_board = initialise_board()
moves_passed = 0
light_move = True
moves = {"Light":60,"Dark ":60}

@app.route('/')
def start():
	global game_board
	return render_template('index.html',game_board=game_board)
	
@app.route('/move')
def handle_move():


	global light_move, game_board, moves

	if light_move:
		curr_col,enemy_col = "Light", "Dark "
	else:
		curr_col,enemy_col = "Dark ", "Light"

	print(moves)

	x = int(request.args.get("x")) - 1
	y = int(request.args.get("y")) - 1


	if legal_move(curr_col,x,y,game_board):
		

		apply_move(game_board,x,y,curr_col)
		moves[curr_col] -= 1

		if legal_move_exists(game_board,enemy_col) and moves[enemy_col]>0:
			cpu_move(game_board,2)
			moves[enemy_col] -= 1
			if not legal_move_exists(game_board,curr_col):
				return jsonify({
						"finished" : game_over_msg(game_board),
						"board" : game_board
					})
		else:
			if not (legal_move_exists(game_board,curr_col) and moves[curr_col]>0):
				return jsonify({
						"finished" : game_over_msg(game_board),
						"board" : game_board
					})


		return jsonify({
			"status" : "success",
			"player" : enemy_col,
			"board" : game_board
			})
	else:
		return jsonify({
			"status" : "fail",
			"message" : "invalid move"
			})

	return "success"



if __name__ == '__main__':
	app.run(debug=True)


