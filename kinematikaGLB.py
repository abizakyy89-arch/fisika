# Animasi Kinematika Gerak Lurus Beraturan (GLB)
# Tema: Kereta Api
# Menggunakan Python + Turtle 

import turtle
import time


# Parameter GLB

v = 100        # kecepatan (pixel/detik)
x0 = -350      # posisi awal (pixel)
y = -50        # posisi rel
dt = 0.05      # selang waktu (detik)

# Setup layar
wn = turtle.Screen()
wn.setup(width=900, height=400)
wn.title("Animasi Kinematika GLB - Kereta Api")
wn.bgcolor("lightblue")
wn.tracer(0)

# Gambar rel kereta
rel = turtle.Turtle()
rel.hideturtle()
rel.speed(0)
rel.penup()
rel.goto(-450, y - 20)
rel.pendown()
rel.pensize(4)
rel.forward(900)

# Kereta Api

train = turtle.Turtle()
train.shape("square")
train.color("red")
train.shapesize(stretch_wid=1.5, stretch_len=4)
train.penup()
train.goto(x0, y)

# Kabin kereta
cabin = turtle.Turtle()
cabin.shape("square")
cabin.color("blue")
cabin.shapesize(stretch_wid=1, stretch_len=2)
cabin.penup()
cabin.goto(x0 + 60, y + 25)

# Teks informasi GLB

info = turtle.Turtle()
info.hideturtle()
info.penup()
info.goto(-430, 130)


# Simulasi GLB
# x = x0 + v * t

t = 0
while True:
    x = x0 + v * t

    train.goto(x, y)
    cabin.goto(x + 60, y + 25)

    info.clear()
    info.write(f"Gerak Lurus Beraturan (GLB)\nKecepatan = {v} px/s\nWaktu = {t:.1f} s\nPosisi = {x:.1f} px",
               font=("Arial", 12, "normal"))

    wn.update()
    time.sleep(dt)
    t += dt

    # Reset jika keluar layar
    if x > 450:
        t = 0
        train.goto(x0, y)
        cabin.goto(x0 + 60, y + 25)
