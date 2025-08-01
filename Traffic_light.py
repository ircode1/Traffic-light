import tkinter as tk

def show_light(color):
    canvas.itemconfig(red_light, fill="gray")
    canvas.itemconfig(yellow_light, fill="gray")
    canvas.itemconfig(green_light, fill="gray")

    if color == "red":
        canvas.itemconfig(red_light, fill="red")
    elif color == "yellow":
        canvas.itemconfig(yellow_light, fill="yellow")
    elif color == "green":
        canvas.itemconfig(green_light, fill="green")

# Main window
root = tk.Tk()
root.title("Traffic Light")
root.geometry("200x300")

# Canvas for lights
canvas = tk.Canvas(root, width=200, height=300, bg="black")
canvas.pack()

# Create lights (circles)
red_light = canvas.create_oval(50, 30, 150, 130, fill="gray")
yellow_light = canvas.create_oval(50, 110, 150, 210, fill="gray")
green_light = canvas.create_oval(50, 190, 150, 290, fill="gray")

# Buttons to control lights
tk.Button(root, text="Red", command=lambda: show_light("red")).pack(fill="x")
tk.Button(root, text="Yellow", command=lambda: show_light("yellow")).pack(fill="x")
tk.Button(root, text="Green", command=lambda: show_light("green")).pack(fill="x")

root.mainloop()