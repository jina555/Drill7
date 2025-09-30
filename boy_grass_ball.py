from pico2d import *
import random


def handle_events():
    pass

def reset_world():
    pass

def updated_world():
    pass

def render_world():
    pass

open_canvas()
reset_world()

while running:
    handle_events()
    updated_world()
    render_world()
    delay(0.05)

close_canvas()