"""
Description: Simple Kessler Syndrome simulation depicted with cellular automata 
representing space with cells with four neighbors.

Usage: Run the script using python3 in the terminal with this usage:
python3 (filename)

Attributes:

"""

class debris_obj: 
    size = 0  
    positionx = 0
    positiony = 0
    parts = 0
    speed = 0
    direction = 0
    mass = 0
    earth_height = 100
    left_neighbor = grid[positionx-1][positiony]
    right_neighbor = grid[positionx+1][positiony]
    upper_neighbor = grid[positionx][positiony-1]
    lower_neighbor = grid[positionx][positiony+1]
    def __init__(self, numparts, speed, direction, mass, earth_height, positionx, positiony):
        self.parts = numparts
        self.speed = speed
        self.direction = direction
        self.mass = mass
        self.earth_height = earth_height
    def surrounding_check():
        
    def collide(debris2):
        collisiondirection = debris2.direction

    def orbit_decay():

    def set_position(x, y):

    def set_neighbors():

    def move():
        while 
        
def create_grid():
    rows = 100
    cols = 100
    grid = [][]
    for i in range(cols):
        for j in range(rows)
            newobj = debris_obj(1, 100, 1, 100, 100, i, j) 
            grid[i][j] += newobj


def simulation():

def main():

