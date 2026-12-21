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
    direction = 0 # initial cardinal direction of debris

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

    def surrounding_check(): #consider if needed

    #Describe this function.    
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
    grid = [][] #Consider grid = []

    for i in range(cols): #Consider for i in range(row):
        #Consider creation of a new row, so row = []
        for j in range(rows) #Consider traversing columns, so for j in range(cols):
            newobj = debris_obj(1, 100, 1, 100, 100, i, j) #Variable naming: new_obj
            grid[i][j] += newobj #Consider deleting, try row.append(new_obj)
        #Consider grid.append(row)
    
    #Missing Return: grid

def simulation():

def main():

