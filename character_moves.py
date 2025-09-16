from pico2d import *

open_canvas()

boy = load_image('character.png')


def move_top():
    print("Moving top")
    for x in range(20, 780, 5):
        draw_boy(x, 550)
    pass


def move_right():
    print("Moving right")
    for y in range(550, 50, -5):
        draw_boy(780, y)
    pass


def move_bottom():
    print("Moving bottom")
    for x in range(780, 20, -5):
        draw_boy(x, 50)
    pass


def move_left():
    print("Moving left")
    for y in range(50, 550, 5):
        draw_boy(20, y)
    pass


def move_rectangle():
    print("Moving rectangle")
    move_top()
    move_right()
    move_bottom()
    move_left()
    pass


def move_circle():
    print("Moving circle")

    r = 200
    for deg in range(0, 360, 5):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)
    pass


def draw_boy(x: float, y: float):
    clear_canvas()
    boy.draw(x, y)
    delay(0.1)
    update_canvas()


def move_triangle_bottom():
    print("Moving triangle bottom")
    for r in range(0, 200, 5):
        x = 300 + r
        y = 300 - (math.sin(math.radians(60)) * 2 / 3 * 100)
        draw_boy(x, y)
    pass


def move_triangle_right():
    print("Moving triangle right")
    for r in range(0, 200, 5):
        x = 500 - (math.cos(math.radians(60)) * r)
        y = 300 - (math.sin(math.radians(60)) * 2 / 3 * 100) + (math.sin(math.radians(60)) * r)
        draw_boy(x, y)
    pass


def move_triangle_left():
    print("Moving triangle left")
    for r in range(0, 200, 5):
        x = 400 - (math.cos(math.radians(60)) * r)
        y = 300 + (math.sin(math.radians(60)) * 4 / 3 * 100) - (math.sin(math.radians(60)) * r)
        draw_boy(x, y)
    pass


def move_triangle():
    print("Moving triangle")
    move_triangle_bottom()
    move_triangle_right()
    move_triangle_left()
    pass


while True:
    move_circle()
    move_rectangle()
    move_triangle()
    break
    pass

close_canvas()
