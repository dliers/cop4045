"""Daniel Liers
Z23716566"""
import turtle
from testif import testif

def draw_branches(level: int, length: float) -> None:
    
    if level == 0:
        return
    
    turtle.forward(length)
    turtle.left(35)
    draw_branches(level - 1, length * 0.65)
    turtle.right(35)
    turtle.right(35)
    draw_branches(level - 1, length * 0.65)
    turtle.left(35)
    turtle.backward(length)


def draw_leaf_straight(level: int, length: float) -> None:
    
    if level < 1 or length <= 0:
        raise ValueError("Level and length must be positive")

    
    turtle.setup(900, 900)
    turtle.title("Recursive Leaf")
    turtle.bgcolor("white")
    turtle.speed(0)
    turtle.delay(0)
    turtle.up()
    turtle.goto(0, -300)
    turtle.setheading(90)
    turtle.down()
    turtle.pencolor("green")
    turtle.pensize(2)
    turtle.forward(length)

    draw_branches(level, length * 0.55)

    turtle.hideturtle()

def strB(n: int, base: int = 10) -> str:
    
    
    if n < 0:
        raise ValueError("Number must be nonnegative")

    if base < 2 or base > 26:
        raise ValueError("Base must be between 2 and 26")

    
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    
    if n < base:
        return digits[n]

    
    return strB(n // base, base) + digits[n % base]


def test_strB() -> None:
 
    testif(strB(0) == "0",
           "Test zero in base 10")   
    testif(strB(25, 2) == "11001",
           "Test conversion to base 2")
    testif(strB(255, 16) == "FF",
           "Test conversion to base 16")
    testif(strB(35, 26) == "19",
           "Test conversion to base 26")



def main() -> None:

    print("Daniel Liers Z23716566")

    print("\nPart B - Base Conversion Tests:")
    test_strB()

    print("\nAdditional Base Conversion Examples:")
    print("strB(42, 2) =", strB(42, 2))
    print("strB(200, 8) =", strB(200, 8))
    print("strB(500, 16) =", strB(500, 16))
    print("strB(75, 26) =", strB(75, 26))

    print("\nPart A - Drawing Recursive Leaf")
    draw_leaf_straight(6, 120)

    turtle.done()


if __name__ == "__main__":
    main()
