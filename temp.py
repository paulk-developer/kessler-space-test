import random
allobjs = []
randomlist = [1, 2, 3, 4]
time = 0

class debris_obj: 
    positionx = 0
    positiony = 0
    speed = 0
    direction = 0
    def __init__(x, y, s, d):
        positionx = x
        positiony = y
        speed = s
        direction = d
    def move():
        match direction:
            case 1:
                positionx + speed
            case 2:
                positionx - speed
            case 3: 
                positiony + speed
            case 4: 
                positiony - speed
def create_sky():
    x = 0
    while x <= 10:
        suggestedObj = debris_obj(random.randrange(0, 100), random.randrange(0,100), (random.choice(randomlist), random.choice(randomlist))
        for i in range(allobjs.size):
            if suggestedObj.
        
