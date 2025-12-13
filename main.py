import pygame # pyright: ignore[reportMissingImports]
import random as r 
import globals as g
import bullet
import enemy
import ship
from pygame.locals import (K_ESCAPE, K_SPACE, K_x, K_r, K_f)

pygame.init()
screen = pygame.display.set_mode([g.SCREEN_WIDTH, g.SCREEN_HEIGHT])
g.ship.surf = pygame.Surface((60, 20))
g.ship.surf.fill((170, 255, 0))
g.ship.rect = g.ship.surf.get_rect()
font = pygame.font.SysFont('Times New Roman', 30)

pygame.time.set_timer(g.ADDENEMY, g.CREATING_ENEMY_TIME_INTERVAL)
g.all_sprites.add(g.ship)

while g.running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            g.running = False
        elif event.type == g.ADDENEMY:
            enemy.createEnemy()
    
    enemy.updateEnemies()
    bullet.updateBullets()
    bullet.checkBulletCollisions()
    
    if g.freeze_timer > 0:
        g.freeze_timer -= 1
    
    pressed_keys = pygame.key.get_pressed()
    if pressed_keys[K_ESCAPE]:
        g.running = False

    if pressed_keys[K_SPACE] and not g.space_pressed:
        bullet.createBullet()
        g.space_pressed = True
    elif not pressed_keys[K_SPACE]:
        g.space_pressed = False
    
    if pressed_keys[K_f] and not g.f_pressed:
        g.freeze_timer = g.FREEZE_DURATION
        g.f_pressed = True
    elif not pressed_keys[K_f]:
        g.f_pressed = False
    
    if pressed_keys[K_r] and not g.r_pressed:
        ship.teleportShip()
        g.r_pressed = True
    elif not pressed_keys[K_r]:
        g.r_pressed = False
        
    if pressed_keys[K_x] and not g.x_pressed:
        g.x_pressed = True
        if not g.stateZero:
            g.ship.rect.top = 0
            g.stateZero = True
        else:
            g.ship.rect.top = g.SCREEN_HEIGHT // 2 
            g.stateZero = False
    elif not pressed_keys[K_x]:
        g.x_pressed = False
    
    ship.updateShip(pressed_keys)
    g.score += 1
    screen.fill((0, 0, 0))
    rect_y = (g.SCREEN_HEIGHT / 2) - (4 / 2) # Center position minus half the height
    pygame.draw.rect(screen, "blue", (0, rect_y, g.SCREEN_WIDTH, 4))
    pygame.display.update()

    if pygame.sprite.spritecollideany(g.ship, g.enemies):
        g.ship.kill()
        g.running = False
        my_font = pygame.font.SysFont('Times New Roman', 48)
        text_surface = my_font.render("Game Over!", False, (255, 0, 0), (0, 0, 0))
        final_score_surface = my_font.render(f"Final Score: {g.score}", False, (255, 255, 255), (0, 0, 0))
        screen.blit(text_surface, (g.SCREEN_WIDTH // 3, g.SCREEN_HEIGHT // 3))
        screen.blit(final_score_surface, (g.SCREEN_WIDTH // 3 - 50, g.SCREEN_HEIGHT // 3 + 60))
        g.there_is_message = True
    
    for entity in g.all_sprites:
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