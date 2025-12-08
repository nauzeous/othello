# Algorithms

## game logic

### valid line logic

takes x,y (coordinates of placed counter), dx, dy (direction of line to check), and colour (colour of player who is playing their turn)

uses a loop to step in direction dx,dy until the colour in the cell is not the enemy colour

when its not the enemy colour, its either
1. None: invalid line
2. current players colour: if more than 1 enemy counter is between the two, then it is a valid line
3. out of bounds: invalid line

### valid move logic

check if any valid lines are made by placing the counter in the selected position, check each direction

if no new lines are made, invalid move, otherwise, it's valid

### possible legal move check

simply brute force every line direction from every tile, could be improved by keeping track of adjacent tiles

## AI logic

simulate a few moves ahead, assuming the human player will play the move that gives them the most counters on that turn

pick the decision tree that gives the player the smallest advantage

