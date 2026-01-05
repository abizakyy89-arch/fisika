import turtle
import math
import time


# PARAMETER FISIKA
v0 = 83            # kecepatan awal
sudut = 60           # sudut lemparan (derajat)
g = 10              # gravitasi
dt = 0.5             # selang waktu

# konversi sudut ke radian
theta = math.radians(sudut)

# SETUP LAYAR
screen = turtle.Screen()
screen.title("Gerak Parabola - Bola Basket")
screen.setup(width=800, height=600)

# GAMBAR RING
ring = turtle.Turtle()
ring.hideturtle()
ring.penup()
ring.goto(250, 50)
ring.pendown()
ring.circle(20)

# BOLA BASKET
bola = turtle.Turtle()
bola.shape("circle")
bola.color("orange")
bola.penup()
bola.goto(-300, 0)

# ANIMASI GERAK PARABOLA
t = 0
x0, y0 = -300, 0

while True:
    x = x0 + v0 * math.cos(theta) * t
    y = y0 + v0 * math.sin(theta) * t - 0.5 * g * t * t

    bola.goto(x, y)

    if y < 0:
        break

    t += dt
    time.sleep(0.05)

time.sleep(2)