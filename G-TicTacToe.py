import pygame
import time
pygame.init()

#window
Gamewindow=pygame.display.set_mode((450,450))
pygame.display.set_caption('Tic Tac Toe')
Gamewindow.fill((96,96,96))

#lines
pygame.draw.line(Gamewindow,(255,255,255),(150,10),(150,440),width=10)
pygame.draw.line(Gamewindow,(255,255,255),(300,10),(300,440),width=10)
pygame.draw.line(Gamewindow,(255,255,255),(10,150),(440,150),width=10)
pygame.draw.line(Gamewindow,(255,255,255),(10,300),(440,300),width=10)
pygame.display.update()

#check the block user selected
def check_block(x,y):
    if x>0 and x<150:
        if y>0 and y<150:
            block=1
        elif y>150 and y<300:
            block=4
        else:
            block=7
    elif x>150 and x<300:
        if y>0 and y<150:
            block=2
        elif y>150 and y<300:
             block=5
        else:
            block=8
    else:
        if y>0 and y<150:
            block=3
        elif y>150 and y<300:
            block=6
        else:
            block=9
    return block

#draw X and O
def draww(block,shape):
    global exist1,exist2,exist3,exist4,exist5,exist6,exist7,exist8,exist9
    if block==1 and exist1==0:
        if shape==0:
            pygame.draw.circle(Gamewindow,(255,255,255),(75,75),45,width=10)
            shape=1
            exist1=1
        else:
            pygame.draw.line(Gamewindow,(255,255,255),(30,30),(120,120),width=10)
            pygame.draw.line(Gamewindow,(255,255,255),(120,30),(30,120),width=10)
            shape=0
            exist1=2
    elif block==2 and exist2==0:
        if shape==0:
            pygame.draw.circle(Gamewindow,(255,255,255),(225,75),45,width=10)
            shape=1
            exist2=1
        else:
            pygame.draw.line(Gamewindow,(255,255,255),(180,30),(270,120),width=10)
            pygame.draw.line(Gamewindow,(255,255,255),(180,120),(270,30),width=10)
            shape=0
            exist2=2
    elif block==3 and exist3==0:
        if shape==0:
            pygame.draw.circle(Gamewindow,(255,255,255),(375,75),45,width=10)
            shape=1
            exist3=1
        else:
            pygame.draw.line(Gamewindow,(255,255,255),(330,30),(420,120),width=10)
            pygame.draw.line(Gamewindow,(255,255,255),(330,120),(420,30),width=10)
            shape=0
            exist3=2
    elif block==4 and exist4==0:
        if shape==0:
            pygame.draw.circle(Gamewindow,(255,255,255),(75,225),45,width=10)
            shape=1
            exist4=1
        else:
            pygame.draw.line(Gamewindow,(255,255,255),(30,180),(120,270),width=10)
            pygame.draw.line(Gamewindow,(255,255,255),(30,270),(120,180),width=10)
            shape=0
            exist4=2
    elif block==5 and exist5==0:
        if shape==0:
            pygame.draw.circle(Gamewindow,(255,255,255),(225,225),45,width=10)
            shape=1
            exist5=1
        else:
            pygame.draw.line(Gamewindow,(255,255,255),(180,180),(270,270),width=10)
            pygame.draw.line(Gamewindow,(255,255,255),(180,270),(270,180),width=10)
            shape=0
            exist5=2
    elif block==6 and exist6==0:
        if shape==0:
            pygame.draw.circle(Gamewindow,(255,255,255),(375,225),45,width=10)
            shape=1
            exist6=1
        else:
            pygame.draw.line(Gamewindow,(255,255,255),(330,180),(420,270),width=10)
            pygame.draw.line(Gamewindow,(255,255,255),(330,270),(420,180),width=10)
            shape=0
            exist6=2
    elif block==7 and exist7==0:
        if shape==0:
            pygame.draw.circle(Gamewindow,(255,255,255),(75,375),45,width=10)
            shape=1
            exist7=1
        else:
            pygame.draw.line(Gamewindow,(255,255,255),(30,330),(120,420),width=10)
            pygame.draw.line(Gamewindow,(255,255,255),(30,420),(120,330),width=10)
            shape=0
            exist7=2
    elif block==8 and exist8==0:
        if shape==0:
            pygame.draw.circle(Gamewindow,(255,255,255),(225,375),45,width=10)
            shape=1
            exist8=1
        else:
            pygame.draw.line(Gamewindow,(255,255,255),(180,330),(270,420),width=10)
            pygame.draw.line(Gamewindow,(255,255,255),(180,420),(270,330),width=10)
            shape=0
            exist8=2
    elif block==9 and exist9==0:
        if shape==0:
            pygame.draw.circle(Gamewindow,(255,255,255),(375,375),45,width=10)
            shape=1
            exist9=1
        else:
            pygame.draw.line(Gamewindow,(255,255,255),(330,330),(420,420),width=10)
            pygame.draw.line(Gamewindow,(255,255,255),(330,420),(420,330),width=10)
            shape=0
            exist9=2
    return shape

#check the winner
def check_win(exist1,exist2,exist3,exist4,exist5,exist6,exist7,exist8,exist9):
    if exist1!=0:
        if exist1==exist2 and exist2==exist3:
            pygame.draw.line(Gamewindow,(0,255,0),(30,75),(420,75),width=5)
            game_over()
        elif exist1==exist4 and exist4==exist7:
            pygame.draw.line(Gamewindow,(0,255,0),(75,30),(75,420),width=5)
            game_over()
        elif exist1==exist5 and exist5==exist9:
            pygame.draw.line(Gamewindow,(0,255,0),(30,30),(420,420),width=5)
            game_over()
            
    if exist2!=0:
        if exist2==exist5 and exist5==exist8:
            pygame.draw.line(Gamewindow,(0,255,0),(225,30),(225,420),width=5)
            game_over()
            
    if exist3!=0:
        if exist3==exist6 and exist6==exist9:
            pygame.draw.line(Gamewindow,(0,255,0),(375,30),(375,420),width=5)
            game_over()
        elif exist3==exist5 and exist5==exist7:
            pygame.draw.line(Gamewindow,(0,255,0),(420,30),(30,420),width=5)
            game_over()
            
    if exist4!=0 and exist4==exist5 and exist5==exist6:
        pygame.draw.line(Gamewindow,(0,255,0),(30,225),(420,225),width=5)
        game_over()
        
    if exist7!=0 and exist7==exist8 and exist8==exist9:
        pygame.draw.line(Gamewindow,(0,255,0),(30,375),(420,375),width=5)
        game_over()

#game over function
def game_over():
    pygame.display.update()
    time.sleep(5)
    pygame.quit()
    quit()

exitGame=False
shape=0
exist1,exist2,exist3,exist4,exist5,exist6,exist7,exist8,exist9=0,0,0,0,0,0,0,0,0
while not exitGame:
    for e in pygame.event.get():
        if e.type==pygame.MOUSEBUTTONDOWN:
            x,y=pygame.mouse.get_pos()
            
            block=check_block(x,y)
    
            shape=draww(block,shape)
            pygame.display.update()
            check_win(exist1,exist2,exist3,exist4,exist5,exist6,exist7,exist8,exist9)
            

            
            
