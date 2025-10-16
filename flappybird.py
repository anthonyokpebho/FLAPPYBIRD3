import pygame
from pygame.locals import *
import random,pyautogui
pygame.init()


screen_width,screen_height=pyautogui.size()

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Flappy Bird')

#define font
font = pygame.font.SysFont('Bauhaus 93', 60)

#define colours


#define game variables
ground_scroll = 0
scroll_speed = 4

#load images
bg = pygame.image.load('pygame/bg.png')
ground_img = pygame.image.load('pygame/ground.png')

bg=pygame.transform.scale(bg,(screen_width,screen_height))
ground_img= pygame.transform.scale(ground_img,(screen_width*1.5,screen_height/4))

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        print("hello")
        self.image=pygame.image.load("pygame/bird1.png")
        self.rect=self.image.get_rect()
        self.rect.x=self.rect.y=200
    def update(self,keys):
        if keys[pygame.K_UP]:
            self.rect.y-=10
group=pygame.sprite.Group()
b=Player()
group.add(b)
while b.rect.bottom<screen_height and b.rect.top>0:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    b.rect.y+=1
    screen.blit(bg,(0,0))
    screen.blit(ground_img,(ground_scroll,screen_height-screen_height/4))
    ground_scroll-=10
    if ground_scroll <-200:
        ground_scroll=0
    group.draw(screen)
    keys=pygame.key.get_pressed()
    b.update(keys)
    pygame.display.update()