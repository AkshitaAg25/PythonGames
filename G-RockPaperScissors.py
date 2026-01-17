import pygame
pygame.init()
import random

#window
Gamewindow=pygame.display.set_mode((550,500))
pygame.display.set_caption("Rock Paper Scissors")
Gamewindow.fill((255,255,255))

a=pygame.transform.scale(pygame.image.load("rock.jpeg"),(150,150))
Gamewindow.blit(a,(30,30))
b=pygame.transform.scale(pygame.image.load("paper.jpeg"),(150,150))
Gamewindow.blit(b,(200,30))
c=pygame.transform.scale(pygame.image.load("scissors.jpeg"),(150,150))
Gamewindow.blit(c,(370,30))
pygame.display.update()

def user(x,y):
    if y>32 and y<172:
        if x>36 and x<169:
            select="rock"
        elif x>204 and x<340 :
            select="paper"
        elif x>376 and x<511 :
            select="scissors"
    else:
        select="none"
    return select

def check_win(select):
    choices=['rock','paper','scissors']
    comp=random.choice(choices)
    computer=pygame.transform.scale(pygame.image.load(comp+".jpeg"),(150,150))
    Gamewindow.blit(computer,(200,200))
    pygame.display.update()
    if(comp=="rock" and select=="paper"):
        check="user wins"
    elif(comp=="rock" and select=="scissors"):
        check="computer wins"
    elif(comp=="paper" and select=="scissors"):
        check="user wins"
    elif(select=="rock" and comp=="paper"):
        check="computer wins"
    elif(select=="rock" and comp=="scissors"):
        check="user wins"
    elif(select=="paper" and comp=="scissors"):
        check="computer wins"
    else:
        check="draw"
        
    font = pygame.font.SysFont('Arial', 30)
    text_surface = font.render(check, True, (0, 0, 0))
    text_rect = text_surface.get_rect()
    text_rect.center = (270, 400)
    Gamewindow.blit(text_surface, text_rect)
    pygame.display.update()
    Gamewindow.fill((255,255,255), text_rect)

exitGame=False
while not exitGame:
    for e in pygame.event.get():
        if e.type==pygame.MOUSEBUTTONDOWN:
            x,y=pygame.mouse.get_pos()
            select=user(x,y)
            check_win(select)





















            
