import turtle
ekran=turtle.Screen()
ekran.bgcolor("red")

kalem=turtle.Turtle()
kalem.pensize(5)
kalem.color("white")
kalem.up()
kalem.goto(-50,+50)
kalem.down()
for i in range(5):
    kalem.forward(100)
    kalem.right(144)
kalem.up()
kalem.goto(0,+200)
kalem.down()
kalem.goto(0,100)
kalem.begin_fill()
kalem.circle(100)
kalem.end_fill()
kalem.color("red")
kalem.begin_fill()
kalem.circle(80)
kalem.end_fill()


"""
for i in range(8):
    for i in range(8):
        kalem.forward(50)
        kalem.right(45)
    kalem.right(45)
    kalem.speed(100000000000000000000000000000)
    kalem.circle(55)
"""




turtle.done()