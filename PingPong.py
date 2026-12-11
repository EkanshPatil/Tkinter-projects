import tkinter
import time
run = True
screen = tkinter.Tk()
player1_score = 0
player2_score = 0
canvas1 = tkinter.Canvas(width=1200,height=700,bg="black")
canvas1.grid(row=1,column=1)
canvas1.create_line(600,0,600,700,fill="white")
canvas1.create_oval(600-35,350-35,675-35,350+75-35,outline="white")
score = canvas1.create_text(600,30,text=f"{player1_score}-{player2_score}",fill="white",font=("comic sans",20,"bold"))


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
    def __init__(self,x,y,radius,colour,paddle1,paddle2):
        self.circle = canvas1.create_oval(x,y,radius+x,radius+y,fill=colour)
        self.velocity_y = +1
        self.velocity_x = -1
        self.paddle1 = paddle1
        self.paddle2 = paddle2
    def draw(self):
        global player1_score
        global player2_score
        canvas1.move(self.circle,self.velocity_x,self.velocity_y)
        location = canvas1.coords(self.circle)
        location1 = canvas1.coords(self.paddle1.rect)
        location2 = canvas1.coords(self.paddle2.rect)
        if location[0] <= 0:
            self.velocity_x = +1
            player2_score +=1
        if location[2] >= 1200:
            self.velocity_x = -1
            player1_score +=1
        if location[1] <= 0:
            self.velocity_y = +1
        if location[3] >= 700:
            self.velocity_y = -1
        if location[0] <= location1[2] and location[1] <= location1[3] and location[3] >= location1[1]:
            self.velocity_x = +1
        if location[2] >= location2[0] and location[3] >= location2[1] and location[1] <= location2[3]:
            self.velocity_x = -1
        canvas1.itemconfigure(score,text=f"{player1_score}-{player2_score}")

player1 = Player(20,100,30,350,"yellow")
player2 = Player(20,100,1150,350,"green")
ball1 = Ball(600,350,20,"white",player1,player2)
canvas1.bind_all("w",player1.move_up)
canvas1.bind_all("s",player1.move_down)
canvas1.bind_all("<KeyPress-Up>",player2.move_up)
canvas1.bind_all("<KeyPress-Down>",player2.move_down)

while run == True:
    player1.draw()
    player2.draw()
    ball1.draw()
    time.sleep(0.001)
    screen.update_idletasks()
    screen.update()
    if player1_score == 10:
        canvas1.create_text(600,350,text=f"Player1 Wins by {player1_score-player2_score} point(s)!",fill="yellow",font=("comic sans",50,"bold"))
        time.sleep(5)
        run = False
    if player2_score == 10:
        canvas1.create_text(600,350,text=f"Player2 Wins by {player2_score-player1_score} point(s)!",fill="green",font=("comic sans",50,"bold"))
        time.sleep(5)
        run = False
screen.mainloop()
