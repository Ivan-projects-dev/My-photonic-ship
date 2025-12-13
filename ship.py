import pygame
import globals as g
import random as r 

def teleport():
    if not g.superporition == True:
        max_attempts = 100
        for _ in range(max_attempts):
            new_x = r.randint(30, g.SCREEN_WIDTH - 30)
            new_y = r.randint(10, g.SCREEN_HEIGHT - 10)
            g.ship.rect.center = (new_x, new_y)
            if not pygame.sprite.spritecollideany(g.ship, g.enemies):
                return 