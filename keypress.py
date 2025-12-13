import globals as g
import regime 
import ship
import bullet
from pygame.locals import (K_ESCAPE, K_SPACE, K_x, K_r, K_f, K_h)

space_pressed = False
f_pressed = False
r_pressed = False
superporition = False
x_pressed = False
h_pressed = False

def handle(pressed_keys):
    global space_pressed, f_pressed, r_pressed, superporition, x_pressed, h_pressed
    if not g.superporition == True:    
        if pressed_keys[K_ESCAPE]:
            g.running = False

        if pressed_keys[K_SPACE] and not space_pressed:
            bullet.createBullet()
            space_pressed = True
        elif not pressed_keys[K_SPACE]:
            space_pressed = False   

        if pressed_keys[K_f] and not f_pressed:
            g.freeze_timer = g.FREEZE_DURATION
            f_pressed = True
        elif not pressed_keys[K_f]:
            f_pressed = False        

        if pressed_keys[K_r] and not r_pressed:
            ship.teleportShip()
            r_pressed = True
        elif not pressed_keys[K_r]:
            r_pressed = False     

        if pressed_keys[K_x] and not x_pressed:
            x_pressed = True
            if not g.stateZero:
                g.ship.rect.top = 0
                g.state = "|0>"
            elif g.stateZero:
                g.ship.rect.top = g.SCREEN_HEIGHT // 2 
                g.state = "|1>"
        elif not pressed_keys[K_x]:
            g.x_pressed = False

    if pressed_keys[K_h] and not h_pressed:
        regime.quantum()
        h_pressed = True
    elif not pressed_keys[K_h]:
        regime.classical()
        h_pressed = False
    return
