from pico2d import *
import math

open_canvas()

boy = load_image('character.png')


def move_top():
    print("Moving top")
    for x in range(20, 780, 5):
        draw_boy(x, 550)


def move_right():
    print("Moving right")
    for y in range(550, 50, -5):
        draw_boy(780, y)


def move_bottom():
    print("Moving bottom")
    for x in range(780, 20, -5):
        draw_boy(x, 50)


def move_left():
    print("Moving left")
    for y in range(50, 550, 5):
        draw_boy(20, y)


def move_rectangle():
    print("Moving rectangle")
    move_top()
    move_right()
    move_bottom()
    move_left()


def move_circle():
    print("Moving circle")
    r = 200
    for deg in range(0, 360, 5):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)


def draw_boy(x: float, y: float):
    clear_canvas()
    boy.draw(x, y)
    delay(0.1)
    update_canvas()


def move_triangle_bottom():
    print("Moving triangle bottom")
    # 밑변: 왼쪽에서 오른쪽으로 이동
    for step in range(0, 201, 5):
        x = 300 + step
        y = 200
        draw_boy(x, y)


def move_triangle_right():
    print("Moving triangle right")
    # 오른쪽 변: 밑변 끝에서 꼭짓점으로 이동
    for step in range(0, 201, 5):
        progress = step / 200.0
        x = 500 - progress * 100  # 500에서 400으로
        y = 200 + progress * 173  # 200에서 373으로 (173 ≈ 100*√3)
        draw_boy(x, y)


def move_triangle_left():
    print("Moving triangle left")
    # 왼쪽 변: 꼭짓점에서 시작점으로 이동
    for step in range(0, 201, 5):
        progress = step / 200.0
        x = 400 - progress * 100  # 400에서 300으로
        y = 373 - progress * 173  # 373에서 200으로
        draw_boy(x, y)


def move_triangle():
    print("Moving triangle")
    move_triangle_bottom()
    move_triangle_right()
    move_triangle_left()


while True:
    move_rectangle()
    move_triangle()
    move_circle()

close_canvas()
