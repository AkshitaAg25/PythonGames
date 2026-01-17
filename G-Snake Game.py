##Snake Game
import random
import pygame
import time
pygame.init()

#window
Gamewindow=pygame.display.set_mode((500,500))   #window width,height
pygame.display.set_caption('The Wierd snake Game')
yellow=(251,236,93)
black=(0,0,0)
red=(255,0,0)
Gamewindow.fill(black)

#snake
snake_width=10
snake_height=10
snake_xaxis=30
snake_yaxis=30
snake_color=yellow
pygame.draw.rect(Gamewindow,snake_color,[snake_xaxis,snake_yaxis,snake_width,snake_height])
pygame.display.update()
body=[[30,30],[30,20]]

exitGame=False

#apple
apple_xaxis=70
apple_yaxis=60

fps = pygame.time.Clock()
direction='DOWN'
score=0

#game over function
def game_over():
    font = pygame.font.SysFont('Arial', 30)
    text_surface = font.render('Game Over Score: '+str(score), True, (255, 255, 255))
    text_rect = text_surface.get_rect()
    text_rect.center = (500 // 2, 500// 2)
    Gamewindow.blit(text_surface, text_rect)
    pygame.display.update()
    time.sleep(2)
    pygame.quit()
    quit()

#MAIN GAME
while not exitGame:
    #snake continuous movement
    if direction=='UP':
        snake_yaxis-=10
    elif direction=='DOWN':
        snake_yaxis+=10
    elif direction=='LEFT':
        snake_xaxis-=10
    elif direction=='RIGHT':
        snake_xaxis+=10

    #snake direction change
    for e in pygame.event.get():
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_UP:
                if direction!='DOWN':   #to avoid reverse of direction
                    direction='UP'
            if e.key==pygame.K_DOWN:
                if direction!='UP':
                    direction='DOWN'
            if e.key==pygame.K_LEFT:
                if direction!='RIGHT':
                    direction='LEFT'
            if e.key==pygame.K_RIGHT:
                if direction!='LEFT':
                    direction='RIGHT'
    
    #score and eat apple
    body.insert(0,[snake_xaxis,snake_yaxis])
    if apple_xaxis==snake_xaxis and apple_yaxis==snake_yaxis:
        apple_xaxis=random.randrange(0,500,10)
        apple_yaxis=random.randrange(0,500,10)
        score+=10
    else:
        body.pop() #remove last
        
    Gamewindow.fill(black)
    pygame.draw.rect(Gamewindow, red,[apple_xaxis,apple_yaxis,10,10])   #draw apple
    
    #display score at top
    font = pygame.font.SysFont('Arial', 30)
    text_surface = font.render('Score:'+str(score), True, (255, 255, 255))
    text_rect = text_surface.get_rect()
    Gamewindow.blit(text_surface, text_rect)
    
    for b in body:
        pygame.draw.rect(Gamewindow,snake_color,[b[0],b[1],snake_width,snake_height])
        
    #update game screen          
    pygame.display.update()
    fps.tick(10)    #snake speed

    #Game over if snake touches its own body
    if [snake_xaxis,snake_yaxis] in body[1:]:
        game_over()
    #snake touches border
    if snake_xaxis==500 or snake_yaxis==500 or snake_xaxis==0 or snake_yaxis==0:
        game_over()







            
