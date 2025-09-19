from pico2d import *
import math

open_canvas(800, 600)

grass = load_image('grass.png')
boy = load_image('character.png')

MIN_X, MAX_X = 20, 780
MIN_Y, MAX_Y = 90, 550

RECT_PATH = [(MIN_X, MIN_Y), (MAX_X, MIN_Y), (MAX_X, MAX_Y), (MIN_X, MAX_Y)]
TRI_PATH = [(400, 100), (MAX_X, MAX_Y), (MIN_X, MAX_Y)]
CIRCLE_CENTER = (400, 300)  # 중심 좌표
CIRCLE_RADIUS = 200        # 반지름을 200으로 변경
CIRCLE_START_POS = (MIN_X, MIN_Y)
CIRCLE_START_ANGLE = math.atan2(CIRCLE_START_POS[1] - CIRCLE_CENTER[1], CIRCLE_START_POS[0] - CIRCLE_CENTER[0])

mode = 0  # 0: 사각, 1: 삼각, 2: 원
rect_idx = 0
tri_idx = 0
speed = 3
circle_speed = 0.02

pos = list(RECT_PATH[0])
circle_angle = CIRCLE_START_ANGLE  # 원 운동 각도를 시작점에서 시작
circle_end_angle = CIRCLE_START_ANGLE + 2 * math.pi  # 한 바퀴 끝 각도

while True:
    clear_canvas()
    grass.draw(400, 30)
    if mode == 0:
        start = RECT_PATH[rect_idx]
        end = RECT_PATH[(rect_idx + 1) % 4]
        dx = end[0] - start[0]
        dy = end[1] - start[1]
        dist = (dx ** 2 + dy ** 2) ** 0.5
        if dist == 0:
            rect_idx = (rect_idx + 1) % 4
            continue
        step_x = dx / dist * speed
        step_y = dy / dist * speed
        pos[0] += step_x
        pos[1] += step_y
        if (dx > 0 and pos[0] >= end[0]) or (dx < 0 and pos[0] <= end[0]):
            pos[0] = end[0]
        if (dy > 0 and pos[1] >= end[1]) or (dy < 0 and pos[1] <= end[1]):
            pos[1] = end[1]
        if pos[0] == end[0] and pos[1] == end[1]:
            rect_idx = (rect_idx + 1) % 4
            if rect_idx == 0:
                mode = 1
                pos = list(TRI_PATH[0])
    elif mode == 1:
        start = TRI_PATH[tri_idx]
        end = TRI_PATH[(tri_idx + 1) % 3]
        dx = end[0] - start[0]
        dy = end[1] - start[1]
        dist = (dx ** 2 + dy ** 2) ** 0.5
        if dist == 0:
            tri_idx = (tri_idx + 1) % 3
            continue
        step_x = dx / dist * speed
        step_y = dy / dist * speed
        pos[0] += step_x
        pos[1] += step_y
        if (dx > 0 and pos[0] >= end[0]) or (dx < 0 and pos[0] <= end[0]):
            pos[0] = end[0]
        if (dy > 0 and pos[1] >= end[1]) or (dy < 0 and pos[1] <= end[1]):
            pos[1] = end[1]
        if pos[0] == end[0] and pos[1] == end[1]:
            tri_idx = (tri_idx + 1) % 3
            if tri_idx == 0:
                mode = 2
                circle_angle = CIRCLE_START_ANGLE  # 원 운동 각도를 시작점에서 시작
                circle_end_angle = CIRCLE_START_ANGLE + 2 * math.pi
    elif mode == 2:
        circle_angle += circle_speed
        pos[0] = CIRCLE_CENTER[0] + CIRCLE_RADIUS * math.cos(circle_angle)
        pos[1] = CIRCLE_CENTER[1] + CIRCLE_RADIUS * math.sin(circle_angle)
        # 한 바퀴 돌았는지 체크 (시작 각도에서 2π만큼 진행)
        if circle_angle >= circle_end_angle:
            mode = 0
            rect_idx = 0
            tri_idx = 0
            pos = list(RECT_PATH[0])
            circle_angle = CIRCLE_START_ANGLE
            circle_end_angle = CIRCLE_START_ANGLE + 2 * math.pi
    pos[0] = max(MIN_X, min(MAX_X, pos[0]))
    pos[1] = max(MIN_Y, min(MAX_Y, pos[1]))
    boy.draw(int(pos[0]), int(pos[1]))
    update_canvas()
    delay(0.01)

close_canvas()
