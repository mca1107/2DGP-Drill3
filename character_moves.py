from pico2d import *
import math
def draw_char(x, y):
    clear_canvas_now()
    grass.draw_now(400, 30)
    boy.draw_now(x, y)
    delay(0.01)
def move_rectangle():
    move_bottom()
    move_right()
    move_top()
    move_left()
def move_bottom():
    for x in range(20, 780, 5):
        draw_char(x, 90)
def move_right():
    for y in range(90, 550, 5):
        draw_char(780, y)
def move_top():
    for x in range(780, 20, -5):
        draw_char(x, 550)
def move_left():
    for y in range(550, 90, -5):
        draw_char(20, y)
def move_triangle():
    move_bottom()
    move_leftUp()
    move_leftDown()
def move_leftUp():
    for i in range(0,381,2):
        x = 780 - i
        y = 90 + 1.3 * i
        draw_char(x, y)
def move_leftDown():
    for i in range(0,381,2):
        x = 400 - i
        y = 580 - 1.3 * i
        draw_char(x, y)
def move_circle():
    r = 200
    for deg in range(0, 360):
        x = 400 + r * math.cos(math.radians(deg))
        y = 300 + r * math.sin(math.radians(deg))
        draw_char(x, y)
open_canvas()
grass = load_image('grass.png')
boy = load_image('character.png')
while True:
    move_rectangle()
    move_triangle()
    move_circle()
close_canvas()