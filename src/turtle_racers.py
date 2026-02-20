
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
        racers = int(input("enter number of racers (2 - 10): "))

        if (2 <= racers <= 10) and (racers.isdigit()):
            return racers
        
        else:
            print("number must be an integer and between 2 and 10")
            continue


# create turtles
def create_turtles():
    pass

# race function
def race():
    pass

def main():
    pass

if __name__ == "__main__":
    main()