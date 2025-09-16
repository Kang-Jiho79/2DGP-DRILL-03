from pico2d import *
import math

open_canvas()

# 이미지 로드
grass = load_image('grass.png')
character = load_image('character.png')


def draw_background():
    """배경 그리기"""
    grass.draw(400, 30)


def draw_character(x, y):
    """캐릭터 그리기"""
    clear_canvas()
    draw_background()
    character.draw(x, y)
    update_canvas()
    delay(0.01)


def move_rectangle():
    """사각형 운동"""
    print("사각형 운동 시작")

    # 상단: 좌 → 우 (50, 550) → (750, 550)
    for x in range(50, 751, 5):
        draw_character(x, 550)

    # 우측: 상 → 하 (750, 550) → (750, 90)
    for y in range(550, 89, -5):
        draw_character(750, y)

    # 하단: 우 → 좌 (750, 90) → (50, 90)
    for x in range(750, 49, -5):
        draw_character(x, 90)

    # 좌측: 하 → 상 (50, 90) → (50, 550)
    for y in range(90, 551, 5):
        draw_character(50, y)


def move_circle():
    """원 운동"""
    print("원 운동 시작")

    center_x, center_y = 400, 320  # 원의 중심점
    radius = 200  # 반지름

    # 360도 회전
    for degree in range(0, 360, 2):
        radian = math.radians(degree)
        x = center_x + radius * math.cos(radian)
        y = center_y + radius * math.sin(radian)
        draw_character(x, y)


def main():
    """메인 함수 - 사각형과 원 운동을 번갈아 무한 반복"""
    running = True

    try:
        while running:
            # 사각형 운동
            move_rectangle()

            # 원 운동
            move_circle()

    except KeyboardInterrupt:
        print("프로그램이 종료됩니다.")

    close_canvas()


if __name__ == "__main__":
    main()
