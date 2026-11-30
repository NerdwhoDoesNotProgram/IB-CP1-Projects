
# IB - Maze Generator Practice

import random as r
import turtle as t

CELL = 40
WALL_CHANCE = 0.35


def setup_screen(rows, cols):
    """Create the screen and the drawing turtle, and return them."""
    screen = t.Screen()
    screen.setup(width=cols * CELL + 100, height=rows * CELL + 100)
    screen.bgcolor("gray20")
    screen.tracer(0)

    pen = t.Turtle()
    pen.speed(0)
    pen.hideturtle()

    return screen, pen


def carve_path(grid):
    """Mark a guaranteed path of 0s from the start to the end."""
    rows = len(grid)
    cols = len(grid[0])

    row = 0
    col = 0

    # Mark the starting cell as a path
    grid[row][col] = 0

    # Continue until we reach the bottom-right corner
    while row != rows - 1 or col != cols - 1:

        # If we are on the last row, we must move right
        if row == rows - 1:
            col += 1

        # If we are on the last column, we must move down
        elif col == cols - 1:
            row += 1

        # Otherwise, randomly choose down or right
        else:
            move = r.choice(["down", "right"])

            if move == "down":
                row += 1
            else:
                col += 1

        # Mark the cell we moved into as a path
        grid[row][col] = 0

    return grid


def generate_maze(rows, cols):
    """Create a grid, carve a path, and fill the remaining cells."""
    grid = [[None for col in range(cols)] for row in range(rows)]

    # Carve the guaranteed path
    carve_path(grid)

    # Fill all cells that are not already part of the path
    for row in range(rows):
        for col in range(cols):

            if grid[row][col] is None:

                if r.random() < WALL_CHANCE:
                    grid[row][col] = 1
                else:
                    grid[row][col] = 0

    return grid


def draw_square(pen, x, y, color):
    """Draw one filled square with its top-left corner at x and y."""
    pen.penup()
    pen.goto(x, y)
    pen.pendown()

    pen.color("gray30", color)
    pen.begin_fill()

    # Draw the square
    for side in range(4):
        pen.forward(CELL)
        pen.right(90)

    pen.end_fill()
    pen.penup()


def draw_maze(pen, grid):
    """Use nested loops to draw every cell in the grid."""
    rows = len(grid)
    cols = len(grid[0])

    # Calculate the top-left corner of the maze
    left = -cols * CELL / 2
    top = rows * CELL / 2

    # Go through every row and column
    for row in range(rows):
        for col in range(cols):

            # Calculate the position of this cell
            x = left + col * CELL
            y = top - row * CELL

            # Choose the color based on the cell
            if row == 0 and col == 0:
                color = "green"

            elif row == rows - 1 and col == cols - 1:
                color = "red"

            elif grid[row][col] == 1:
                color = "black"

            else:
                color = "white"

            # Draw the cell
            draw_square(pen, x, y, color)


def main():
    """Ask for maze size, generate the maze, and draw it."""

    # Ask the user to choose the maze dimensions
    rows = int(input("How many rows? (minimum 6): "))
    cols = int(input("How many columns? (minimum 6): "))

    # Make sure the maze is large enough
    while rows < 6 or cols < 6:
        print("The maze must be at least 6 rows and 6 columns.")
        rows = int(input("How many rows? (minimum 6): "))
        cols = int(input("How many columns? (minimum 6): "))

    # Set up, generate, and draw the maze
    screen, pen = setup_screen(rows, cols)
    grid = generate_maze(rows, cols)
    draw_maze(pen, grid)

    # Show the finished drawing
    screen.update()
    screen.mainloop()


main()
