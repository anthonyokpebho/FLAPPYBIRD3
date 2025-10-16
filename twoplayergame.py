import pygame,random,time,pyautogui
pygame.init()
font1=pygame.font.SysFont("Impact",25)
font2=pygame.font.SysFont("Impact",50)
Gamestate="play"
w,h=pyautogui.size()
sc=pygame.display.set_mode((w,h))
pygame.display.set_caption("2 Player Games")
bck=pygame.transform.scale(pygame.image.load("pygame\space background.jpg"),(w,h))
shipw,shiph=80,80
rship=pygame.transform.scale(pygame.image.load("pygame/redspaceship.png"),(shipw,shiph))
bship=pygame.transform.scale(pygame.image.load("pygame/bluespaceship.png"),(shipw,shiph))
p1,p2=rship,bship
p1=pygame.transform.rotate(p1,90)
p2=pygame.transform.rotate(p2,-90)
rhit=pygame.USEREVENT+1
bhit=pygame.USEREVENT+2



def handleships(rrect,brect,keypressed):
    if keypressed[pygame.K_DOWN] and rrect.y+rrect.height<h:
        rrect.y+=15
    if keypressed[pygame.K_UP] and rrect.y>0:
        rrect.y-=15
    if keypressed[pygame.K_RIGHT] and rrect.x+rrect.width<w:
        rrect.x+=15
    if keypressed[pygame.K_LEFT] and rrect.x>0:
        rrect.x-=15
    if keypressed[pygame.K_s] and brect.y+brect.height<h:
        brect.y+=15
    if keypressed[pygame.K_w] and brect.y>0:
        brect.y-=15
    if keypressed[pygame.K_d] and brect.x+brect.width<w:
        brect.x+=15
    if keypressed[pygame.K_a] and brect.x>0:
        brect.x-=15




def handlebullets(rbullets,rrect,bbullets,brect):
    for i in rbullets:
        i.x-=10
        if i.x<0:
            rbullets.remove(i)
        for o in bbullets:
            if i.colliderect(o):
                rbullets.remove(i)
                bbullets.remove(o)
                break
        if i.colliderect(brect):
            rbullets.remove(i)
    for o in bbullets:
        o.x+=10
        if o.x>w:
            bbullets.remove(o)
        if o.colliderect(rrect):
            bbullets.remove(o)

    

def output(rrect,brect,rbullets,bbullets):
    sc.blit(bck,(0,0))
    sc.blit(p1,(rrect.x,rrect.y))
    sc.blit(p2,(brect.x,brect.y))
    for i in rbullets:
        pygame.draw.rect(sc,"red",i)
    for a in bbullets:
        pygame.draw.rect(sc,"blue",a)
    # pygame.draw.rect(sc,"RED",rrect)
    # pygame.draw.rect(sc,"BLUE",brect)
    pygame.display.update()
def m():
    rrect=pygame.Rect(w-100,h/2,shipw,shiph)
    brect=pygame.Rect(50,h/2,shipw,shiph)
    rbullets,bbullets=[],[]
    rhealth,bhealth=10,10
    while 1:
        for e in pygame.event.get():
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_RSHIFT:
                    bullet1=pygame.Rect(rrect.x,rrect.y+rrect.height/2,20,10)
                    rbullets.append(bullet1)
                if e.key==pygame.K_LSHIFT:
                    bullet2=pygame.Rect(brect.x+rrect.width,brect.y+brect.height/2,20,10)
                    bbullets.append(bullet2)
            if e.type==pygame.K_e:
                    pygame.QUIT
                    pygame.quit()

        output(rrect,brect,rbullets,bbullets)
        keypressed=pygame.key.get_pressed()
        handleships(rrect,brect,keypressed)
        handlebullets(rbullets,rrect,bbullets,brect)
        pygame.display.update()

m()