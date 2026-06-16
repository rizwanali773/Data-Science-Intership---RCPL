from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

screen = Screen()   # Creating screen object
screen.setup( width= 600, height= 600)

screen.bgcolor("#9ACC99")   # Define color to my window
screen.title("Snake King")  # Define title for my window
screen.tracer(0)

snake = Snake()   # Snake Object
food = Food()   # Object of Food class
scoreboard = Scoreboard()

# Game Loop:
game_is_on = True

def game_loop():

    global game_is_on

    if game_is_on:
        screen.update()
        snake.move()

        # Food collision
        if snake.head.distance(food) < 15:
            food.refresh()
            snake.extend()
            scoreboard.increase_score()
            
        # Wall collision
        if( snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280 ):
            game_is_on = False
            scoreboard.game_over()


        # Self collision
        for segment in snake.segments[1:]:
            
            if snake.head.distance( segment ) < 10:
                game_is_on = False
                scoreboard.game_over()

    
    screen.ontimer( game_loop, 100 )



# Restart Function:

def restart_game():

    global game_is_on
    if not game_is_on:
        snake.reset()
        scoreboard.reset()
        game_is_on = True


# Keybord on click movement define inside snake.py
screen.listen()
screen.onkey( snake.up, "Up" )
screen.onkey( snake.down, "Down")
screen.onkey( snake.left, "Left")
screen.onkey( snake.right, "Right")
screen.onkey( restart_game, "r")


# Start loop:
game_loop()

screen.mainloop()































# screen.exitonclick()     # To hold the output screen
