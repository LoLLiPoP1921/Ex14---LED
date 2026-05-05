from tkinter import *

light = False

def on_click():
    global light

    if light is False:
        light = True
        bulb.config(image=lights_on)
    else:
        light = False
        bulb.config(image=lights_off)

window = Tk()
window.geometry("420x420")
window.title("Ex24 - LED")
window.config(background="black")

lights_on = PhotoImage(file="img/lights_on.png")
lights_off = PhotoImage(file="img/lights_off.png")
bulb = Label(window,
             padx="20",
             pady="20",
             bg="black",
             image=lights_off)

button = Button(window,
                text="on/off")
button.config(command=on_click,
              font=("Ariel",50,"bold"))

bulb.pack()
button.pack()

window.mainloop()