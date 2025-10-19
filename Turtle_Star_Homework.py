import turtle
t = turtle.Turtle()
x = input("Please enter the size of the figure: ")
y = input("Please enter the pensize of the figure: ")
x = int(x)
y = int(y)
def draw_star(size_of_figure, pensizee):
    if size_of_figure >= 100:
        a = "red"
    else:
        a = "blue"
    t.pensize(pensizee)
    t.pencolor(a)
    for i in range(5):
        t.forward(size_of_figure)
        t.right(144)

draw_star(x, y)





