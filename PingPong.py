import tkinter

screen = tkinter.Tk()

canvas1 = tkinter.Canvas(width=1200,height=700,bg="black")
canvas1.grid(row=1,column=1)

class Player():
    def __init__(self,width,height,x,y,colour):
        self.rect = canvas1.create_rectangle(x,y,x+width,y+height,fill=colour)
        self.velocity_y = 0

    def draw(self):
        canvas1.move(self.rect,0,self.velocity_y)
    
    def move_up(self,event):
        self.velocity_y -= 5

    def move_down(self,event): 
        self.velocity_y += 5

player1 = Player(20,100,1150,350,"green")
player2 = Player(20,100,30,350,"yellow")
canvas1.bind_all("w",player1.move_up)
canvas1.bind_all("s",player1.move_down)
canvas1.bind_all("<KeyPress-Up>",player2.move_up)
canvas1.bind_all("KeyPress-Down>",player2.move_down)

while True:
    player1.draw()
    player2.draw
    screen.update_idletasks()
    screen.update()

screen.mainloop()