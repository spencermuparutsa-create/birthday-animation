import pygame
pygame.init()

WIDTH = 500
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH,HEIGHT))
back = pygame.image.load("lesson 3 - animation/images/images.jpeg")
back1 = pygame.transform.scale(back,(500,500))
back2 = pygame.image.load("lesson 3 - animation/images/birthday.jpg")
back3 = pygame.transform.scale(back2,(500,500))
back4 = pygame.image.load("lesson 3 - animation/images/image.jpeg")
back5 = pygame.transform.scale(back4,(500,500))
back6 = pygame.image.load("lesson 3 - animation/images/balloons.jpeg")
back7 = pygame.transform.scale(back6,(500,500))

#print(pygame.font.get_fonts())
font = pygame.font.SysFont("partyletplain",40)
font1 = pygame.font.SysFont("noteworthy",35)
font2 = pygame.font.SysFont("chalkboard",23)
font3 = pygame.font.SysFont("bradleyhand",30)

text1 = font.render("Happy Birthday!",True,"purple")
text2 = font1.render("Hope This Year Is Great!",True,"#FF4995")
text3 = font2.render("Wishing You Many More Years Of Happiness!",True,"#0F7AD8")
text4 = font3.render("Have The Best Birthday Ever!",True,"#00C368")

screen.fill("purple")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    screen.blit(back1,(0,0))
    screen.blit(text1,(150,140))
    pygame.display.update()
    pygame.time.wait(2000)
    screen.blit(back3,(0,0))
    screen.blit(text2,(140,300))
    pygame.display.update()
    pygame.time.wait(2000)
    screen.blit(back5,(0,0))
    screen.blit(text3,(30,140))
    pygame.display.update()
    pygame.time.wait(2000)
    screen.blit(back7,(0,0))
    screen.blit(text4,(50,170))
    pygame.display.update()
    pygame.time.wait(2000)
