import turtle as t
from fibonacci import fibo

t.bgcolor('black')
t.pensize(2)
f = t.turtles()

def square(x) :
    t.pendown()
    for i in range(4) :
        t.pencolor('white')
        t.forward(x)
        t.left(90)
        i=i+1

    t.penup()

def curve(x) :
    square(x)
    t.pencolor('red')
    t.pendown()
    t.circle(x, 90)

#jangan banyak banyak misal (15)
n = int(input("Masukkan Batas Fibonacci : "))

x = []
for i in range(n) :
    x.append(fibo(i))

print(x)

t.penup()
#t.goto(-150,100)

for i in x :
    curve(i)