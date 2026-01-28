from turtle import Screen
import time
from snakegame.food import Food          # <--- FIXED PATH
from snakegame.snakegame import Snake    # <--- FIXED PATH

# Setup Screen
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)

# Initialize Objects
snake = Snake()
food = Food()

# Event Listeners
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

# Game Loop
game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    # Detect collision with food
    if snake.head.distance(food) < 15:
        print("food nom nom")
        food.refresh()  # Make sure the refresh() method exists in food.py!
        # You probably want to extend the snake here too:
        # snake.extend()

screen.exitonclick()