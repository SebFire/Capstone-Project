import gameController
import pygame
from threading import Thread
import datetime

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1000, 620))
clock = pygame.time.Clock()
dt = 0
g= gameController
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
c=pygame.joystick.Joystick(0)

def disp():
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    
    screen.fill("black")
        
    pygame.draw.circle(screen, "red", player_pos, 40)
    
    (xd,yd) = c.get_hat(0)
    a=c.get_button(0)
    b=c.get_button(1)
    x=c.get_button(2)
    y=c.get_button(3)
    lS=c.get_button(4)
    rS=c.get_button(5)
    select=c.get_button(6)
    start=c.get_button(7)
    lT=c.get_button(8)
    rT=c.get_button(9)
        
    if yd==1:
        player_pos.y -= 300 * dt
    if yd==-1:
        player_pos.y += 300 * dt
    if xd==-1:
        player_pos.x -= 300 * dt
    if xd==1:
        player_pos.x += 300 * dt
        
        
    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate independent physics.
    dt = clock.tick(60) / 1000
    return dt
    

if __name__ == "__main__":
    while True:
        disp()
        # Thread(target=g.dpadL(g.gp))
        # Thread(target=g.dpadU(g.gp))
        # Thread(target=g.dpadD(g.gp))
        # Thread(target=g.dpadR(g.gp))
        # Thread(target=g.faceA(g.gp))
        # Thread(target=g.faceB(g.gp))
        # Thread(target=g.faceX(g.gp))
        # Thread(target=g.faceY(g.gp))
        # Thread(target=g.start(g.gp))
        # Thread(target=g.select(g.gp))
        # Thread(target=g.rShoulder(g.gp))
        # Thread(target=g.lShoulder(g.gp))
        # Thread(target=g.rThumb(g.gp))
        # Thread(target=g.lThumb(g.gp))
        




