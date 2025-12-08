from flask import Flask
import json
from game_engine import *

app = Flask(__name__)


@app.route('/')
def start():
	board = initialise_board()
	

if __name__ == '__main__':
	app.run()


