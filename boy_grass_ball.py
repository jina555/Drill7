from pico2d import *
import random

class Grass:
    def __init__(self):
        self.image=load_image('grass.png')

    def draw(self):
        self.image.draw(400,30)

    def update(self):
        pass

class Boy:
    def __init__(self):
        self.x,self.y=random.randint(0,800),90
        self.frame=random.randint(0,7)
        self.image=load_image('run_animation.png')

    def update(self):
        self.frame=(self.frame+1)%8
        self.x+=5

    def draw(self):
        self.image.clip_draw(self.frame*100,0,100,100,self.x,self.y)


class Ball_small:
    def __init__(self):
        self.x,self.y=random.randint(0,800),599
        self.frame=0
        self.speed=random.randint(3,7)
        self.image=load_image('ball21x21.png')

    def update(self):
        if self.y>=50:
            self.y-=self.speed

    def draw(self):
        self.image.draw(self.x,self.y)

class Ball_big:
    def __init__(self):
        self.x,self.y=random.randint(0,800),599
        self.frame=0
        self.speed=random.randint(2,5)
        self.image=load_image('ball41x41.png')

    def update(self):
        if self.y>=50:
            self.y-=self.speed

    def draw(self):
        self.image.draw(self.x,self.y)

def handle_events():
    global running
    events=get_events()
    for event in events:
        if event.type==SDL_QUIT:
            running = False
        elif event.type==SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running=False


def reset_world():
    global running
    global grass
    global team
    global world
    global balls
    global balls2


    running=True
    world=[]

    grass=Grass()
    world.append(grass)

    team=[Boy()for i in range(10)]
    world+=team

    balls=[Ball_small() for i in range(10)]
    world+=balls

    balls2=[Ball_big() for i in range(10)]
    world+=balls2







def updated_world():
    for o in world:
        o.update()
    pass

def render_world():
    clear_canvas()
    for o in world:
        o.draw()
    update_canvas()


open_canvas()
reset_world()

while running:
    handle_events()
    updated_world()
    render_world()
    delay(0.05)

close_canvas()