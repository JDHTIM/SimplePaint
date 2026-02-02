from turtle import *
t = Turtle()
t.color('black')
t.shape('circle')
t.speed(0)
t.pensize(5)
print('''Для смены цвета используйте клавиши:
g - зелёный
r - красный
y - жёлтый
b - синий
shift - чёрный''')
print('''Для изменения толщины пера используйте клавиши:
1 - очень тонкий
2 - тонкий
3 - средний
4 - толстый
5 - очень толстый
''')
print('''Ещё полезные функции:
ctrl - включить режим заливки
alt - отключить режим заливки
(стрелочки) - отрисовка прямых линий
0 - ластик
delete - очистить экран
''')

def draw(x, y):
    t.goto(x, y)
def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()
def setGreen():
    t.color('green')
def setRed():
    t.color('red')
def setYellow():
    t.color('yellow')
def setBlue():
    t.color('blue')
def setBlack():
    t.color('black')
def moveup():
    t.setheading(90)
    t.forward(5)
def movedown():
    t.setheading(270)
    t.forward(5)
def moveright():
    t.setheading(0)
    t.forward(5)
def moveleft():
    t.setheading(180)
    t.forward(5)
def size1():
    t.pensize(1)
def size2():
    t.pensize(3)
def size3():
    t.pensize(5)
def size4():
    t.pensize(10)
def size5():
    t.pensize(20)
def fill1():
    t.begin_fill()
def fill2():
    t.end_fill()
def eraser():
    t.color('white', 'black')
def clear_():
    t.clear()

scr = getscreen()
scr.onscreenclick(move)
scr.listen()
scr.onkey(setGreen, 'g')
scr.onkey(setRed, 'r')
scr.onkey(setBlue, 'b')
scr.onkey(setYellow, 'y')
scr.onkey(setBlack, 'shift')
t.ondrag(draw, btn = 1)
scr.onkey(moveup, 'up')
scr.onkey(movedown, 'down')
scr.onkey(moveright, 'right')
scr.onkey(moveleft, 'left')
scr.onkey(size1, '1')
scr.onkey(size2, '2')
scr.onkey(size3, '3')
scr.onkey(size4, '4')
scr.onkey(size5, '5')
scr.onkey(fill1, 'ctrl')
scr.onkey(fill2, 'alt')
scr.onkey(eraser, '0')
scr.onkey(clear_, 'delete')
