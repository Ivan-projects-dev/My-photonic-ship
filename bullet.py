import pygame
import globals as g

def createBullet():
    bullet = pygame.sprite.Sprite()
    bullet.surf = pygame.Surface((10, 5))
    bullet.surf.fill((255, 255, 0))
    bullet.rect = bullet.surf.get_rect(center=(g.ship.rect.right, g.ship.rect.centery))
    bullet.speed = 10
    g.bullets.add(bullet)
    g.all_sprites.add(bullet)

def updateBullets():
    for bullet in g.bullets:
        bullet.rect.move_ip(bullet.speed, 0)
        if bullet.rect.left > g.SCREEN_WIDTH:
            bullet.kill()

def checkBulletCollisions():
    g.score
    for bullet in g.bullets:
        hit_enemies = pygame.sprite.spritecollide(bullet, g.enemies, True)
        if hit_enemies:
            bullet.kill()
            g.score += 10 
