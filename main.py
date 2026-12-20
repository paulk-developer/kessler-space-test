"""
Description: 

Usage: 

Attributes:
"""

class debris_obj:   
    #Constant:
    #Consider EARTH_RADIUS = 6371000 (meters)
    #Consider different name: debris_altitude
    earth_height = 100 #distance debris is from earth's surface

    positionx = 0 #Use a separator: i.e. position_x or pos_x or x_pos
    positiony = 0  #Use a separator: i.e. position_y or pos_y or y_pos

    parts = 0 # debris can break into additional pieces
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

    #Describe this function: falling height.
    def orbit_decay():

    def set_position(x, y):

    def set_neighbors():
        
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

