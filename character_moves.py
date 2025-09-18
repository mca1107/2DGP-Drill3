from pico2d import *
import math
def move_rectangle():
    pass
def move_triangle():
    pass
def move_circle():
    r = 200
    for deg in range(0, 360):
        x = 400 + r * math.cos(math.radians(deg))
        y = 300 + r * math.sin(math.radians(deg))
        clear_canvas_now()
        boy.draw_now(x, y)
        delay(0.01)
    pass
open_canvas()
grass = load_image('grass.png')
boy = load_image('character.png')
while True:
    move_rectangle()
    move_triangle()
    move_circle()
    pass
close_canvas()