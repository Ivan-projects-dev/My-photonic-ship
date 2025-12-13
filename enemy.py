import pygame
import globals as g
import random as r 

def createEnemy():
    enemy = pygame.sprite.Sprite()
    enemy.surf = pygame.Surface((20, 10))
    enemy.surf.fill((255, 0, 0))
    enemy_X = r.randint(g.SCREEN_WIDTH + 20, g.SCREEN_WIDTH + 100)
    enemy_Y = r.randint(0, g.SCREEN_HEIGHT)
    enemy.rect = enemy.surf.get_rect(center=(enemy_X, enemy_Y))
    enemy.speed = r.randint(5, 20)
    g.enemies.add(enemy)
    g.all_sprites.add(enemy)

def updateEnemies():
    if g.freeze_timer > 0:
        return 
    for enemy in g.enemies:
        enemy.rect.move_ip(-enemy.speed, 0)
        if enemy.rect.right < 0:
            enemy.kill()            