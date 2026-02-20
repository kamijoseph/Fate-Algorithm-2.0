
# turtle racers
import turtle
import random

# canvas dimensions and colors
WIDTH, HEIGHT = 700, 500
COLORS = [
    "cyan",
    "green",
    "blue",
    "orange",
    "brown",
    "red",
    "purple",
    "pink",
    "yellow",
    "black"
]

# racers
def get_racers_number():
    racers = 0

    while True:

        racers = input("enter number of racers (2 - 10): ")
        if racers.isdigit():
            racers = int(racers)
        else:
            ("input a numeric value")
            continue

        if (2 <= racers <= 10):
            return racers
        else:
            print("number must be an integer and between 2 and 10")


# create turtles
def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)
    for idx, color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape("turtle")
        racer.left(90)
        racer.penup()
        racer.setpos(
            -WIDTH // 2 + (idx + 1) * spacingx,
            -HEIGHT // 2 + 20
        )
        racer.pendown()
        turtles.append(racer)
    return turtles

# race function
def race(turtles, colors):
    while True:
        for racing_turtle in turtles:
            distance = random.randrange(1, 20)
            racing_turtle.forward(distance)

            x, y = racing_turtle.pos()
            if y >= HEIGHT // 2 - 10:
                return colors[turtles.index(racing_turtle)]

def main():
    
    # initialise the screen
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("racing turtles")
    
    # initialise racers
    racers = get_racers_number()

    # intialise turtles
    random.shuffle(COLORS)
    colors = COLORS[:racers]
    turtles = create_turtles(colors)

    # racing
    winner = race(turtles, colors)
    print(f"the winner is: {winner}")


if __name__ == "__main__":
    main()