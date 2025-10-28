# Draws a design using repeated circles using Python's turtle module.

import turtle

# Program constants
MAX_NUM_CIRCLES = 24# Number of circles to draw
ANGLE = 15          # Angle to turn
ANIMATION_SPEED = 0 # Animation speed

# Program variables
radius = 100        # Radius of each circle

# Set the animation speed.
turtle.speed(ANIMATION_SPEED)

# Draw 24 circles, with the turtle tilted by 15 degrees after each circle is drawn.
for x in range(MAX_NUM_CIRCLES):
    turtle.circle(radius)
    turtle.left(ANGLE)

turtle.exitonclick()  # waits until you click on the turtle window to close it.

