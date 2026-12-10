import turtle
import random

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 650
STEP = 20
LIMIT = 280

INITIAL_DELAY = 120
MIN_DELAY = 60

delay = INITIAL_DELAY
score = 0
high_score = 0
direction = "stop"
segments = []

screen = turtle.Screen()
screen.title("Snake Game Using Turtle")
screen.setup(width=WINDOW_WIDTH, height=WINDOW_HEIGHT)
screen.bgcolor("#101820")
screen.tracer(0)

border = turtle.Turtle()
border.hideturtle()
border.speed(0)
border.color("#87909A")
border.pensize(3)
border.penup()
border.goto(-290, -290)
border.pendown()

for _ in range(4):
    border.forward(580)
    border.left(90)

border.penup()

head = turtle.Turtle()
head.shape("square")
head.color("#7CFC00")
head.penup()
head.goto(0, 0)

food = turtle.Turtle()
food.shape("circle")
food.color("#FF4D4D")
food.penup()
food.goto(0, 100)

scoreboard = turtle.Turtle()
scoreboard.hideturtle()
scoreboard.penup()
scoreboard.color("white")
scoreboard.goto(0, 290)

message = turtle.Turtle()
message.hideturtle()
message.penup()
message.color("white")


def update_score():
    scoreboard.clear()
    scoreboard.goto(0, 290)
    scoreboard.write(
        f"Score: {score}    High Score: {high_score}",
        align="center",
        font=("Arial", 16, "bold")
    )


def place_food():
    grid = range(-LIMIT + STEP, LIMIT, STEP)

    occupied = {
        tuple(round(value) for value in head.position())
    }

    occupied.update(
        tuple(round(value) for value in segment.position())
        for segment in segments
    )

    available = [
        (x, y)
        for x in grid
        for y in grid
        if (x, y) not in occupied
    ]

    if not available:
        return False

    food.goto(*random.choice(available))
    return True


def create_segment(position):
    segment = turtle.Turtle()
    segment.shape("square")
    segment.color("#3CB371")
    segment.penup()
    segment.goto(position)
    return segment

def go_up():
    global direction
    if direction != "down":
        direction = "up"


def go_down():
    global direction
    if direction != "up":
        direction = "down"


def go_left():
    global direction
    if direction != "right":
        direction = "left"


def go_right():
    global direction
    if direction != "left":
        direction = "right"


def move_head():
    if direction == "up":
        head.sety(head.ycor() + STEP)

    elif direction == "down":
        head.sety(head.ycor() - STEP)

    elif direction == "left":
        head.setx(head.xcor() - STEP)

    elif direction == "right":
        head.setx(head.xcor() + STEP)


def show_game_over():
    message.clear()
    message.goto(0, 0)
    message.write(
        "Game over! Restarting...",
        align="center",
        font=("Arial", 18, "bold")
    )

    screen.update()
    screen.ontimer(restart_round, 800)


def restart_round():
    global score, delay, direction

    head.goto(0, 0)
    direction = "stop"

    for segment in segments:
        segment.hideturtle()

    segments.clear()

    score = 0
    delay = INITIAL_DELAY

    message.clear()
    place_food()
    update_score()

    screen.update()
    screen.ontimer(game_loop, delay)


def game_loop():
    global score, high_score, delay

    previous_tail_position = (
        segments[-1].position() if segments else head.position()
    )

    if direction != "stop":
        next_x = head.xcor()
        next_y = head.ycor()

        if direction == "up":
            next_y += STEP
        elif direction == "down":
            next_y -= STEP
        elif direction == "left":
            next_x -= STEP
        elif direction == "right":
            next_x += STEP

        if abs(next_x) > LIMIT or abs(next_y) > LIMIT:
            show_game_over()
            return

        for i in range(len(segments) - 1, 0, -1):
            segments[i].goto(segments[i - 1].position())

        if segments:
            segments[0].goto(head.position())

        move_head()

    if head.distance(food) < STEP / 2:
        score += 10
        high_score = max(score, high_score)

        segments.append(create_segment(previous_tail_position))
        delay = max(MIN_DELAY, delay - 2)

        if not place_food():
            update_score()
            message.goto(0, 0)
            message.write(
                f"You win! Final score: {score}",
                align="center",
                font=("Arial", 18, "bold")
            )
            screen.update()
            return

        update_score()

    if any(
        head.distance(segment) < STEP / 2
        for segment in segments
    ):
        show_game_over()
        return

    screen.update()
    screen.ontimer(game_loop, delay)



screen.listen()
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")

place_food()
update_score()
screen.update()

screen.ontimer(game_loop, delay)

turtle.done()