import pygame
import globals as g
import random as r 
from pygame.locals import (K_UP, K_DOWN, K_LEFT, K_RIGHT)

def updateShip(pressed_keys):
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
    if g.stateZero and g.ship.rect.top <= 0:
        g.ship.rect.top = 0
    elif not g.stateZero and g.ship.rect.top <= (g.SCREEN_HEIGHT // 2) - 2:
        g.ship.rect.top = (g.SCREEN_HEIGHT // 2) - 3
    if not g.stateZero and g.ship.rect.bottom >= g.SCREEN_HEIGHT:
        g.ship.rect.bottom = g.SCREEN_HEIGHT
    elif g.stateZero and g.ship.rect.bottom >= g.SCREEN_HEIGHT // 2:
        g.ship.rect.bottom = g.SCREEN_HEIGHT // 2

def teleportShip():
    if not g.superporition == True:
        max_attempts = 100
        for _ in range(max_attempts):
            new_x = r.randint(30, g.SCREEN_WIDTH - 30)
            new_y = r.randint(10, g.SCREEN_HEIGHT - 10)
            g.ship.rect.center = (new_x, new_y)
            if not pygame.sprite.spritecollideany(g.ship, g.enemies):
                return 