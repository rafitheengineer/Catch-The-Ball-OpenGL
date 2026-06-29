from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

# Window
WIDTH, HEIGHT = 800, 600

# Paddle
paddle_x = 330
paddle_y = 40
paddle_len = 140

# Ball
ball_x = 400
ball_y = 550
radius = 15

score = 0

# ---------- Draw Pixel ----------

def pixel(x, y):
    glBegin(GL_POINTS)
    glVertex2i(int(x), int(y))
    glEnd()

# ---------- Midpoint Line ----------

def draw_line(x1, y1, x2, y2):

    dx = x2 - x1
    dy = y2 - y1

    d = 2 * dy - dx

    x = x1
    y = y1

    while x <= x2:

        pixel(x, y)

        if d < 0:
            d += 2 * dy
        else:
            d += 2 * (dy - dx)
            y += 1

        x += 1

# ---------- Midpoint Circle ----------

def circle_points(cx, cy, x, y):

    pixel(cx+x, cy+y)
    pixel(cx-x, cy+y)

    pixel(cx+x, cy-y)
    pixel(cx-x, cy-y)

    pixel(cx+y, cy+x)
    pixel(cx-y, cy+x)

    pixel(cx+y, cy-x)
    pixel(cx-y, cy-x)

def draw_circle(cx, cy, r):

    x = 0
    y = r

    d = 1-r

    while x <= y:

        circle_points(cx, cy, x, y)

        if d < 0:
            d += 2*x + 3
        else:
            d += 2*(x-y) + 5
            y -= 1

        x += 1

# ---------- Paddle ----------

def paddle():

    glColor3f(1,1,1)

    draw_line(
        paddle_x,
        paddle_y,
        paddle_x+paddle_len,
        paddle_y
    )

# ---------- Ball ----------

def ball():

    glColor3f(1,0,0)

    draw_circle(
        ball_x,
        ball_y,
        radius
    )
    # ---------- Animation ----------

ball_speed = 4
game_over = False

def update(value):
    global ball_y, ball_x, score, game_over

    if not game_over:

        ball_y -= ball_speed

        # Collision with paddle
        if (paddle_y <= ball_y-radius <= paddle_y+5 and
            paddle_x <= ball_x <= paddle_x+paddle_len):

            score += 1
            print("Score:", score)

            ball_y = HEIGHT-30
            ball_x = random.randint(30, WIDTH-30)

        # Miss
        elif ball_y < 0:
            game_over = True

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)


# ---------- Keyboard ----------

def special(key, x, y):

    global paddle_x

    if game_over:
        return

    if key == GLUT_KEY_LEFT:
        paddle_x -= 25

    elif key == GLUT_KEY_RIGHT:
        paddle_x += 25

    if paddle_x < 0:
        paddle_x = 0

    if paddle_x+paddle_len > WIDTH:
        paddle_x = WIDTH-paddle_len


def keyboard(key, x, y):

    global game_over, score, ball_x, ball_y

    key = key.decode()

    if key == 'r':

        score = 0
        game_over = False

        ball_x = 400
        ball_y = 550


# ---------- Display ----------

def display():

    glClear(GL_COLOR_BUFFER_BIT)

    glPointSize(2)

    paddle()

    ball()

    glutSwapBuffers()


# ---------- Init ----------

def init():

    glClearColor(0,0,0,1)

    glMatrixMode(GL_PROJECTION)

    gluOrtho2D(0, WIDTH, 0, HEIGHT)


# ---------- Main ----------

import random

glutInit()

glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)

glutInitWindowSize(WIDTH, HEIGHT)

glutCreateWindow(b"Catch The Ball")

init()

glutDisplayFunc(display)

glutSpecialFunc(special)

glutKeyboardFunc(keyboard)

glutTimerFunc(16, update, 0)

glutMainLoop()