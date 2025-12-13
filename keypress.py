import globals as g
import regime 
import ship
import bullet
from pygame.locals import (K_UP, K_DOWN, K_LEFT, K_RIGHT, K_ESCAPE, K_SPACE, K_x, K_r, K_f, K_h)

space_pressed = f_pressed = r_pressed = superporition = x_pressed = h_pressed = False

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
            ship.teleport()
            r_pressed = True
        elif not pressed_keys[K_r]:
            r_pressed = False     

        if pressed_keys[K_x] and not x_pressed:
            x_pressed = True            
            g.stateZero = not g.stateZero
            if g.stateZero:
                g.ship.rect.top = 0
                g.state = "|0>"
            else:
                g.ship.rect.top = g.central + 4
                g.state = "|1>"
        elif not pressed_keys[K_x]:
            g.x_pressed = False

    if pressed_keys[K_h] and not h_pressed:
        regime.quantum()
        match g.state:
            case "|0>":
                g.state == "|+>"
            case "|1>":
                g.state == "|->" 
        h_pressed = True
    elif not pressed_keys[K_h]:
        regime.classical()
        match g.state:
            case "|+>":
                g.state == "|0>"
            case "|->":
                g.state == "|1>" 
        h_pressed = False
    return

def move(pressed_keys):
    if not g.superporition == True:
        if pressed_keys[K_UP]:
            g.ship.rect.move_ip(0, -5)
        if pressed_keys[K_DOWN]:
            g.ship.rect.move_ip(0, 5)
        if pressed_keys[K_LEFT]:
            g.ship.rect.move_ip(-5, 0)
        if pressed_keys[K_RIGHT]:
            g.ship.rect.move_ip(5, 0)
        if g.ship.rect.left < 0:
            g.ship.rect.left = 0
        if g.ship.rect.right > g.SCREEN_WIDTH:
            g.ship.rect.right = g.SCREEN_WIDTH

        if g.stateZero:          
            if g.ship.rect.top < 0:
                g.ship.rect.top = 0
            if g.ship.rect.top > g.central - 20:
                g.ship.rect.top = g.central - 20            
        else:
            if g.ship.rect.top < g.central + 4:
                g.ship.rect.top = g.central + 4
            if g.ship.rect.top > g.SCREEN_HEIGHT - 20:
                g.ship.rect.top = g.SCREEN_HEIGHT - 20
    return