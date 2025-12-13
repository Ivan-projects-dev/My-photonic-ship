import pygame # pyright: ignore[reportMissingImports]
import random as r 
from pygame.locals import (  # pyright: ignore[reportMissingImports]
    K_UP, K_DOWN, K_LEFT, K_RIGHT, K_ESCAPE, K_SPACE, K_x, K_r, K_f)
 
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
pygame.init()
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
ship = pygame.sprite.Sprite()
ship.surf = pygame.Surface((60, 20))
ship.surf.fill((170, 255, 0))
ship.rect = ship.surf.get_rect()
score = 0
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
    if ship.rect.right > SCREEN_WIDTH:
        ship.rect.right = SCREEN_WIDTH
    if stateZero and ship.rect.top <= 0:
        ship.rect.top = 0
    elif not stateZero and ship.rect.top <= (SCREEN_HEIGHT // 2) - 2:
        ship.rect.top = (SCREEN_HEIGHT // 2) - 3
    if not stateZero and ship.rect.bottom >= SCREEN_HEIGHT:
        ship.rect.bottom = SCREEN_HEIGHT
    elif stateZero and ship.rect.bottom >= SCREEN_HEIGHT // 2:
        ship.rect.bottom = SCREEN_HEIGHT // 2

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
        if bullet.rect.left > SCREEN_WIDTH:
            bullet.kill()

CREATING_ENEMY_TIME_INTERVAL = 250
ADDENEMY = pygame.USEREVENT + 1
pygame.time.set_timer(ADDENEMY, CREATING_ENEMY_TIME_INTERVAL)
enemies = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()
all_sprites.add(ship)

def createEnemy():
    enemy = pygame.sprite.Sprite()
    enemy.surf = pygame.Surface((20, 10))
    enemy.surf.fill((255, 0, 0))
    enemy_X = r.randint(SCREEN_WIDTH + 20, SCREEN_WIDTH + 100)
    enemy_Y = r.randint(0, SCREEN_HEIGHT)
    enemy.rect = enemy.surf.get_rect(center=(enemy_X, enemy_Y))
    enemy.speed = r.randint(5, 20)
    enemies.add(enemy)
    all_sprites.add(enemy)

def updateEnemies():
    if freeze_timer > 0:
        return 
    for enemy in enemies:
        enemy.rect.move_ip(-enemy.speed, 0)
        if enemy.rect.right < 0:
            enemy.kill()

def checkBulletCollisions():
    global score
    for bullet in bullets:
        hit_enemies = pygame.sprite.spritecollide(bullet, enemies, True)
        if hit_enemies:
            bullet.kill()
            score += 10 

def teleportShip():
    max_attempts = 100
    for _ in range(max_attempts):
        new_x = r.randint(30, SCREEN_WIDTH - 30)
        new_y = r.randint(10, SCREEN_HEIGHT - 10)
        ship.rect.center = (new_x, new_y)
        if not pygame.sprite.spritecollideany(ship, enemies):
            return 

there_is_message = False
running = True
space_pressed = False
f_pressed = False
r_pressed = False
x_pressed = False
stateZero = True
freeze_timer = 0
FREEZE_DURATION = 60  

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == ADDENEMY:
            createEnemy()
    
    updateEnemies()
    updateBullets()
    checkBulletCollisions()
    
    if freeze_timer > 0:
        freeze_timer -= 1
    
    pressed_keys = pygame.key.get_pressed()
    if pressed_keys[K_ESCAPE]:
        running = False

    if pressed_keys[K_SPACE] and not space_pressed:
        createBullet()
        space_pressed = True
    elif not pressed_keys[K_SPACE]:
        space_pressed = False
    
    if pressed_keys[K_f] and not f_pressed:
        freeze_timer = FREEZE_DURATION
        f_pressed = True
    elif not pressed_keys[K_f]:
        f_pressed = False
    
    if pressed_keys[K_r] and not r_pressed:
        teleportShip()
        r_pressed = True
    elif not pressed_keys[K_r]:
        r_pressed = False
        
    if pressed_keys[K_x] and not x_pressed:
        x_pressed = True
        if not stateZero:
            ship.rect.top = 0
            stateZero = True
        else:
            ship.rect.top = SCREEN_HEIGHT // 2 
            stateZero = False
    elif not pressed_keys[K_x]:
        x_pressed = False
    
    updateShip(pressed_keys)
    score += 1
    screen.fill((0, 0, 0))
    rect_y = (SCREEN_HEIGHT / 2) - (4 / 2) # Center position minus half the height
    pygame.draw.rect(screen, "blue", (0, rect_y, SCREEN_WIDTH, 4))
    pygame.display.update()

    if pygame.sprite.spritecollideany(ship, enemies):
        ship.kill()
        running = False
        my_font = pygame.font.SysFont('Times New Roman', 48)
        text_surface = my_font.render("Game Over!", False, (255, 0, 0), (0, 0, 0))
        final_score_surface = my_font.render(f"Final Score: {score}", False, (255, 255, 255), (0, 0, 0))
        screen.blit(text_surface, (SCREEN_WIDTH // 3, SCREEN_HEIGHT // 3))
        screen.blit(final_score_surface, (SCREEN_WIDTH // 3 - 50, SCREEN_HEIGHT // 3 + 60))
        there_is_message = True
    
    for entity in all_sprites:
        screen.blit(entity.surf, entity.rect)
    
    score_surface = font.render(f"Score: {score}", False, (255, 255, 255))
    screen.blit(score_surface, (10, 10))

    if freeze_timer > 0:
        freeze_surface = font.render(f"FREEZE: {freeze_timer // 30 + 1}s", False, (0, 255, 255))
        screen.blit(freeze_surface, (10, 50))

    pygame.display.flip()

    if there_is_message:
        pygame.time.wait(2000)
    pygame.time.Clock().tick(30)

pygame.quit()