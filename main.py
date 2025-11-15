import turtle

# Window setup
win = turtle.Screen()
win.title("Simple Pong")
win.bgcolor("black")
win.setup(width=800, height=600)
win.tracer(0)

# Left paddle
left = turtle.Turtle()
left.speed(0)
left.shape("square")
left.color("white")
left.shapesize(stretch_wid=5, stretch_len=1)
left.penup()
left.goto(-350, 0)

# Right paddle
right = turtle.Turtle()
right.speed(0)
right.shape("square")
right.color("white")
right.shapesize(stretch_wid=5, stretch_len=1)
right.penup()
right.goto(350, 0)

# Ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.dx = 0.2
ball.dy = 0.2

# Score
score_left = 0
score_right = 0
scoreboard = turtle.Turtle()
scoreboard.speed(0)
scoreboard.color("white")
scoreboard.penup()
scoreboard.hideturtle()
scoreboard.goto(0, 260)
scoreboard.write("0 : 0", align="center", font=("Courier", 24, "normal"))

# Paddle movement
def left_up():
    y = left.ycor()
    left.sety(y + 20)

def left_down():
    y = left.ycor()
    left.sety(y - 20)

def right_up():
    y = right.ycor()
    right.sety(y + 20)

def right_down():
    y = right.ycor()
    right.sety(y - 20)

win.listen()
win.onkeypress(left_up, "w")
win.onkeypress(left_down, "s")
win.onkeypress(right_up, "Up")
win.onkeypress(right_down, "Down")

# Game loop
while True:
    win.update()

    # Move ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Top/bottom bounce
    if ball.ycor() > 290 or ball.ycor() < -290:
        ball.dy *= -1

    # Score reset
    if ball.xcor() > 390:
        score_left += 1
        ball.goto(0, 0)
        ball.dx *= -1
        scoreboard.clear()
        scoreboard.write(f"{score_left} : {score_right}", align="center", font=("Courier", 24, "normal"))

    if ball.xcor() < -390:
        score_right += 1
        ball.goto(0, 0)
        ball.dx *= -1
        scoreboard.clear()
        scoreboard.write(f"{score_left} : {score_right}", align="center", font=("Courier", 24, "normal"))

    # Paddle collision
    if (340 < ball.xcor() < 350) and (right.ycor() - 50 < ball.ycor() < right.ycor() + 50):
        ball.dx *= -1

    if (-350 < ball.xcor() < -340) and (left.ycor() - 50 < ball.ycor() < left.ycor() + 50):
        ball.dx *= -1

