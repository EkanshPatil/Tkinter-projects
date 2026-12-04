import tkinter
import time
screen = tkinter.Tk()

canvas1 = tkinter.Canvas(width=1200,height=700,bg="black")
canvas1.grid(row=1,column=1)
canvas1.create_line(600,0,600,700,fill="white")
canvas1.create_oval(600-35,350-35,675-35,350+75-35,outline="white")


class Player():
    def __init__(self,width,height,x,y,colour):
        self.rect = canvas1.create_rectangle(x,y,x+width,y+height,fill=colour)
        self.velocity_y = 0

    def draw(self):
        canvas1.move(self.rect,0,self.velocity_y)
        location = canvas1.coords(self.rect)
        if location[1] <= 0:
            self.velocity_y = 0
        if location[3] >= 700:
            self.velocity_y = 0 
    
    def move_up(self,event):
        self.velocity_y = -1

    def move_down(self,event): 
        self.velocity_y = +1

class Ball():
    def __init__(self,x,y,radius,colour):
        self.circle = canvas1.create_oval(x,y,radius+x,radius+y,fill=colour)
        self.velocity_y = +1
        self.velocity_x = -1
    def draw(self):
        canvas1.move(self.circle,self.velocity_x,self.velocity_y)
        location = canvas1.coords(self.circle)
        if location[0] <= 0:
            self.velocity_x = +1
        if location[2] >= 1200:
            self.velocity_x = -1
        if location[1] <= 0:
            self.velocity_y = +1
        if location[3] >= 700:
            self.velocity_y = -1

ball1 = Ball(600,350,20,"white")

player1 = Player(20,100,1150,350,"green")
player2 = Player(20,100,30,350,"yellow")
canvas1.bind_all("w",player1.move_up)
canvas1.bind_all("s",player1.move_down)
canvas1.bind_all("<KeyPress-Up>",player2.move_up)
canvas1.bind_all("<KeyPress-Down>",player2.move_down)

while True:
    player1.draw()
    player2.draw()
    ball1.draw()
    time.sleep(0.001)
    screen.update_idletasks()
    screen.update()

screen.mainloop()
