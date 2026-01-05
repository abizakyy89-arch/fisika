# Animasi Kinematika Gerak Lurus Berubah Beraturan (GLBB)
# Kasus: Pesawat Take Off (bergerak ke atas dengan percepatan konstan)
# Menggunakan Python + Turtle

import turtle
import time


# Parameter Fisika (GLBB)
a = 80    # percepatan ke atas (px/s^2)
v0 = 0    # kecepatan awal (px/s)
y0 = -180 # posisi awal (landasan)
dt = 0.05       # selang waktu (s)

# Setup layar
wn = turtle.Screen()
wn.setup(width=600, height=500)
wn.title("Animasi GLBB - Roket Meluncur")
wn.bgcolor("skyblue")
wn.tracer(0)

# Gambar landasan
runway = turtle.Turtle()
runway.hideturtle()
runway.speed(0)
runway.penup()
runway.goto(-300, y0 - 20)
runway.pendown()
runway.pensize(4)
runway.color("black")
runway.forward(600)

# Roket
pesawat = turtle.Turtle()
pesawat.shape("triangle")
pesawat.color("red")
pesawat.shapesize(1.5)
pesawat.setheading(90)   # menghadap ke atas
pesawat.penup()
pesawat.goto(0, y0)

# Teks Informasi

info = turtle.Turtle()
info.hideturtle()
info.penup()
info.goto(-280, 190)

# Simulasi GLBB
# Rumus: y = y0 + v0*t + 1/2*a*t^2 0
# v = v0 + a*t

t = 0
while True:
    y = y0 + v0 * t + 0.5 * a * t**2
    v = v0 + a * t

    pesawat.goto(0, y)

    info.clear()
    info.write(
        f"GLBB - Roket\n"
        f"t = {t:.2f} s\n"
        f"y = {y:.1f} px\n"
        f"v = {v:.1f} px/s\n"
        f"a = {a} px/s²",
        font=("Arial", 12, "normal")
    )

    wn.update()
    time.sleep(dt)
    t += dt

    # Reset jika Roket keluar layar atas
    if y > 230:
        t = 0
        pesawat.goto(0, y0)