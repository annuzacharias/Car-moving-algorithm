import tkinter as tk
import math

WIDTH = 900
HEIGHT = 600

car_x = -200
car_y = 420
wheel_angle = 0

root = tk.Tk()
root.title("Jeep Moving on Road Animation")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT)
canvas.pack()


# ---------- Pixel ----------
def put_pixel(x, y, color="black"):
    canvas.create_rectangle(x, y, x+2, y+2, outline=color, fill=color)


# ---------- DDA Line ----------
def draw_line_dda(x1, y1, x2, y2, color="black"):

    dx = x2 - x1
    dy = y2 - y1

    steps = int(max(abs(dx), abs(dy)))

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    for i in range(steps):
        put_pixel(int(x), int(y), color)
        x += x_inc
        y += y_inc


# ---------- Bresenham Line ----------
def draw_line_bresenham(x1, y1, x2, y2, color="white"):

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    p = 2 * dy - dx
    y = y1

    for x in range(x1, x2):

        put_pixel(x, y, color)

        if p >= 0:
            y += 1
            p += 2*dy - 2*dx
        else:
            p += 2*dy


# ---------- Midpoint Circle ----------
def draw_circle(xc, yc, r, color="black"):

    x = 0
    y = r
    p = 1 - r

    while x <= y:

        pts = [
            (xc+x, yc+y),(xc-x, yc+y),
            (xc+x, yc-y),(xc-x, yc-y),
            (xc+y, yc+x),(xc-y, yc+x),
            (xc+y, yc-x),(xc-y, yc-x)
        ]

        for px, py in pts:
            put_pixel(px, py, color)

        x += 1

        if p < 0:
            p += 2*x + 1
        else:
            y -= 1
            p += 2*(x-y) + 1


# ---------- Filled Circle (Sun) ----------
def draw_filled_circle(xc, yc, r, color="yellow"):

    for y in range(-r, r):
        x = int((r**2 - y**2) ** 0.5)

        for i in range(xc-x, xc+x):
            put_pixel(i, yc+y, color)


# ---------- Translation ----------
def translate(x, y, tx, ty):
    return x+tx, y+ty


# ---------- Background ----------
def draw_background():

    canvas.create_rectangle(0,0,WIDTH,350,fill="skyblue",outline="")
    canvas.create_rectangle(0,350,WIDTH,HEIGHT,fill="lightgreen",outline="")


# ---------- Sun ----------
def draw_sun():

    draw_filled_circle(750,100,40,"yellow")
    draw_circle(750,100,40,"orange")


# ---------- Mountains ----------
def draw_mountains():

    canvas.create_polygon(0,350,200,150,400,350,fill="gray")
    canvas.create_polygon(300,350,500,180,700,350,fill="dimgray")


# ---------- Trees ----------
def draw_tree(x,y):

    canvas.create_rectangle(x,y,x+15,y+60,fill="brown")
    canvas.create_oval(x-20,y-30,x+35,y+20,fill="darkgreen")


# ---------- Road ----------
def draw_road():

    canvas.create_rectangle(0,420,WIDTH,520,fill="gray")

    for i in range(0,WIDTH,80):
        draw_line_bresenham(i,470,i+40,470,"white")


# ---------- Wheel ----------
def draw_wheel(cx,cy,r):

    global wheel_angle

    draw_circle(cx,cy,r,"black")

    for i in range(4):

        angle = math.radians(wheel_angle + i*90)

        x = cx + r*math.cos(angle)
        y = cy + r*math.sin(angle)

        draw_line_dda(cx,cy,int(x),int(y),"black")


# ---------- Jeep ----------
def draw_jeep(x,y):

    # body
    canvas.create_rectangle(x,y-40,x+140,y,fill="darkgreen")

    # roof
    canvas.create_rectangle(x+30,y-70,x+110,y-40,fill="darkgreen")

    # windows
    canvas.create_rectangle(x+40,y-65,x+70,y-45,fill="lightblue")
    canvas.create_rectangle(x+75,y-65,x+105,y-45,fill="lightblue")

    # front bumper
    canvas.create_rectangle(x+140,y-25,x+155,y-10,fill="black")

    # wheels
    draw_wheel(x+35,y+5,18)
    draw_wheel(x+105,y+5,18)

    # spare wheel
    draw_circle(x+140,y-40,12,"black")


# ---------- Animation ----------
def animate():

    global car_x, car_y, wheel_angle

    canvas.delete("all")

    draw_background()
    draw_sun()
    draw_mountains()

    draw_tree(100,330)
    draw_tree(200,340)
    draw_tree(650,330)

    draw_road()

    draw_jeep(int(car_x),int(car_y))

    # faster translation
    car_x,car_y = translate(car_x,car_y,10,0)

    wheel_angle += 25

    if car_x > WIDTH:
        car_x = -200

    root.after(30,animate)


animate()
root.mainloop()