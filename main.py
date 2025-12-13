import pygame # pyright: ignore[reportMissingImports]
import random as r 
import globals as g
from pygame.locals import (  # pyright: ignore[reportMissingImports]
    K_UP, K_DOWN, K_LEFT, K_RIGHT, K_ESCAPE, K_SPACE, K_x, K_r, K_f)

pygame.init()
screen = pygame.display.set_mode([g.SCREEN_WIDTH, g.SCREEN_HEIGHT])
ship = pygame.sprite.Sprite()
ship.surf = pygame.Surface((60, 20))
ship.surf.fill((170, 255, 0))
ship.rect = ship.surf.get_rect()
font = pygame.font.SysFont('Times New Roman', 30)
bullets = pygame.sprite.Group()

def updateShip(pressed_keys):
    if pressed_keys[K_UP]:
        ship.rect.move_ip(0, -5)
    if pressed_keys[K_DOWN]:
        ship.rect.move_ip(0, 5)
    if pressed_keys[K_LEFT]:
        ship.rect.move_ip(-5, 0)
    if pressed_keys[K_RIGHT]:
        ship.rect.move_ip(5, 0)
    if ship.rect.left < 0:
        ship.rect.left = 0
    if ship.rect.right > g.SCREEN_WIDTH:
        ship.rect.right = g.SCREEN_WIDTH
    if g.stateZero and ship.rect.top <= 0:
        ship.rect.top = 0
    elif not g.stateZero and ship.rect.top <= (g.SCREEN_HEIGHT // 2) - 2:
        ship.rect.top = (g.SCREEN_HEIGHT // 2) - 3
    if not g.stateZero and ship.rect.bottom >= g.SCREEN_HEIGHT:
        ship.rect.bottom = g.SCREEN_HEIGHT
    elif g.stateZero and ship.rect.bottom >= g.SCREEN_HEIGHT // 2:
        ship.rect.bottom = g.SCREEN_HEIGHT // 2

def createBullet():
    bullet = pygame.sprite.Sprite()
    bullet.surf = pygame.Surface((10, 5))
    bullet.surf.fill((255, 255, 0))
    bullet.rect = bullet.surf.get_rect(center=(ship.rect.right, ship.rect.centery))
    bullet.speed = 10
    bullets.add(bullet)
    all_sprites.add(bullet)

def updateBullets():
    for bullet in bullets:
        bullet.rect.move_ip(bullet.speed, 0)
        if bullet.rect.left > g.SCREEN_WIDTH:
            bullet.kill()

pygame.time.set_timer(g.ADDENEMY, g.CREATING_ENEMY_TIME_INTERVAL)
enemies = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()
all_sprites.add(ship)

def createEnemy():
    enemy = pygame.sprite.Sprite()
    enemy.surf = pygame.Surface((20, 10))
    enemy.surf.fill((255, 0, 0))
    enemy_X = r.randint(g.SCREEN_WIDTH + 20, g.SCREEN_WIDTH + 100)
    enemy_Y = r.randint(0, g.SCREEN_HEIGHT)
    enemy.rect = enemy.surf.get_rect(center=(enemy_X, enemy_Y))
    enemy.speed = r.randint(5, 20)
    enemies.add(enemy)
    all_sprites.add(enemy)

def updateEnemies():
    if g.freeze_timer > 0:
        return 
    for enemy in enemies:
        enemy.rect.move_ip(-enemy.speed, 0)
        if enemy.rect.right < 0:
            enemy.kill()

def checkBulletCollisions():
    g.score
    for bullet in bullets:
        hit_enemies = pygame.sprite.spritecollide(bullet, enemies, True)
        if hit_enemies:
            bullet.kill()
            g.score += 10 

def teleportShip():
    max_attempts = 100
    for _ in range(max_attempts):
        new_x = r.randint(30, g.SCREEN_WIDTH - 30)
        new_y = r.randint(10, g.SCREEN_HEIGHT - 10)
        ship.rect.center = (new_x, new_y)
        if not pygame.sprite.spritecollideany(ship, enemies):
            return 

while g.running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            g.running = False
        elif event.type == g.ADDENEMY:
            createEnemy()
    
    updateEnemies()
    updateBullets()
    checkBulletCollisions()
    
    if g.freeze_timer > 0:
        g.freeze_timer -= 1
    
    pressed_keys = pygame.key.get_pressed()
    if pressed_keys[K_ESCAPE]:
        g.running = False

    if pressed_keys[K_SPACE] and not g.space_pressed:
        createBullet()
        g.space_pressed = True
    elif not pressed_keys[K_SPACE]:
        g.space_pressed = False
    
    if pressed_keys[K_f] and not g.f_pressed:
        g.freeze_timer = g.FREEZE_DURATION
        g.f_pressed = True
    elif not pressed_keys[K_f]:
        g.f_pressed = False
    
    if pressed_keys[K_r] and not g.r_pressed:
        teleportShip()
        g.r_pressed = True
    elif not pressed_keys[K_r]:
        g.r_pressed = False
        
    if pressed_keys[K_x] and not g.x_pressed:
        g.x_pressed = True
        if not g.stateZero:
            ship.rect.top = 0
            g.stateZero = True
        else:
            ship.rect.top = g.SCREEN_HEIGHT // 2 
            g.stateZero = False
    elif not pressed_keys[K_x]:
        g.x_pressed = False
    
    updateShip(pressed_keys)
    g.score += 1
    screen.fill((0, 0, 0))
    rect_y = (g.SCREEN_HEIGHT / 2) - (4 / 2) # Center position minus half the height
    pygame.draw.rect(screen, "blue", (0, rect_y, g.SCREEN_WIDTH, 4))
    pygame.display.update()

    if pygame.sprite.spritecollideany(ship, enemies):
        ship.kill()
        g.running = False
        my_font = pygame.font.SysFont('Times New Roman', 48)
        text_surface = my_font.render("Game Over!", False, (255, 0, 0), (0, 0, 0))
        final_score_surface = my_font.render(f"Final Score: {g.score}", False, (255, 255, 255), (0, 0, 0))
        screen.blit(text_surface, (g.SCREEN_WIDTH // 3, g.SCREEN_HEIGHT // 3))
        screen.blit(final_score_surface, (g.SCREEN_WIDTH // 3 - 50, g.SCREEN_HEIGHT // 3 + 60))
        g.there_is_message = True
    
    for entity in all_sprites:
        screen.blit(entity.surf, entity.rect)
    
    score_surface = font.render(f"Score: {g.score}", False, (255, 255, 255))
    screen.blit(score_surface, (10, 10))

    if g.freeze_timer > 0:
        freeze_surface = font.render(f"FREEZE: {g.freeze_timer // 30 + 1}s", False, (0, 255, 255))
        screen.blit(freeze_surface, (10, 50))

    pygame.display.flip()

    if g.there_is_message:
        pygame.time.wait(2000)
    pygame.time.Clock().tick(30)

pygame.quit()