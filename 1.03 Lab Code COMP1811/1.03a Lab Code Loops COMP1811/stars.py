# Draws 2 stars using Python's turtle module.
# One is drawn in the middle of the window (default position)
# and the other at a random position.

import turtle
import random

# Program constants
ANIMATION_SPEED = 0     # Animation speed (speed is a value from 0..10, where
                        # 0 is fastest; 10 is fast; 6 is normal; 3 is; 1 is slowest

# Set the animation speed.
turtle.speed(ANIMATION_SPEED)

# Draw 5 corner star
angle = 144             # Angle to turn
distance = 100          # Distance to move (will determine star size)
for i in range (1,6):
   turtle.left(angle)   # left(angle) changes current direction counter-clockwise or anti-clockwise by "angle" degrees.
   turtle.forward(distance) # forward(distance) moves turtle "distance" number of steps (pixels) in current direction.
                        # If the pen is down (pendown()) a line will be drawn as the turtle moves forward.
                        # If "distance" is a negative number, the turtle will move backwards "distance" number of pixels.

# Move to a random position in window
turtle.penup()          # raise drawing pen so that no line is drawn when moving
turtle.goto(random.randint(-300, 300), random.randint(-300, 300))  # move to a position with random x, y coordinates
turtle.pendown()        # lower drawing pen again so a line is drawn when moving

# Draw 8 side star
angle = 135
distance = 80
for i in range (1,9):
   turtle.left(angle)
   turtle.forward(distance)

turtle.exitonclick()  # waits until you click on the turtle window to close it.