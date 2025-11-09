from turtle import Turtle, Screen

mouse = Turtle()


def go_forward():
    mouse.forward(10)


def go_backward():
    mouse.backward(10)


def turn_left():
    mouse.left(20)


def turn_right():
    mouse.right(20)


def clear():
    mouse.clear()


my_screen = Screen()
my_screen.listen()
my_screen.onkey(key="w", fun=go_forward)
my_screen.onkey(key="s", fun=go_backward)
my_screen.onkey(key="a", fun=turn_left)
my_screen.onkey(key="d", fun=turn_right)
my_screen.onkey(key="c", fun=clear)
my_screen.exitonclick()