import turtle
import random
import math

wn = turtle.Screen()
wn.title("Shooting Target Game")
wn.bgcolor("lightblue")
wn.setup(width=600, height=600)

target = turtle.Turtle()
target.penup()
target.hideturtle()
target.speed(0)

score = 0
score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.goto(0, 260)
score_writer.write(f"Score: {score}", align="center", font=("Arial", 24, "normal"))

def draw_target(x, y, radii=[40, 27, 14], colors=["red", "white", "blue"]):
    target.clear()
    for radius, color in zip(radii, colors):
        target.goto(x, y - radius)
        target.pendown()
        target.begin_fill()
        target.color(color)
        target.circle(radius)
        target.end_fill()
        target.penup()

target_x = random.randint(-200, 200)
target_y = random.randint(-200, 200)
draw_target(target_x, target_y)

def shoot(x, y):
    global target_x, target_y, score
    distance = math.hypot(x - target_x, y - target_y)
    if distance < 40:
        score += 1
        score_writer.clear()
        score_writer.write(f"Score: {score}", align="center", font=("Arial", 24, "normal"))
        target_x = random.randint(-200, 200)
        target_y = random.randint(-200, 200)
        draw_target(target_x, target_y)
    else:
        print("Missed!")

wn.onscreenclick(shoot)
wn.mainloop()
