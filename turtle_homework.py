import turtle as t
t.Screen().bgcolor("orange")
sc = t.Screen()
t.color("black")
t.title("Welcome to Turtle")
b = t.Turtle()
# square
b.begin_fill()
for i in range(4):
    b.forward(100)
    b.left(90)
b.end_fill()

b.pu()
b.goto(200,200)
b.pd()

# hexagon
b.fillcolor("red")
b.begin_fill()
for i in range(6):
    b.forward(100)
    b.right(60)
    
b.end_fill()

b.pu()
b.goto(-150,-150)
b.pd()

#star
b.fillcolor("blue")
b.begin_fill()
for i in range(5):
    b.forward(65)
    b.right(108)
    b.forward(65)
    b.left(36)
b.end_fill()

b.pu()
b.goto(150,-150)
b.pd()

#triangle
b.fillcolor("green")
b.begin_fill()
for i in range(3):
    b.forward(200)
    b.left(120)
b.end_fill()

b.pu()
b.goto(-150,150)
b.pd()

#rectangle
b.fillcolor("purple")
b.begin_fill()
for i in range(2):
    b.forward(250)
    b.left(90)
    b.forward(130)
    b.left(90)
b.end_fill()    

b.pu()
b.goto(-250,0)
b.pd()
#circle
b.fillcolor("pink")
b.begin_fill()
b.circle(75)
b.end_fill()

t.done()
