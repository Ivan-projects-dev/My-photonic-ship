import pygame # pyright: ignore[reportMissingImports]
import random as r 
import globals as g
import bullet
import enemy
import ship
import keypress

pygame.init()
g.setup()
g.ship.surf = pygame.Surface((60, 20))
g.ship.surf.fill((170, 255, 0))
g.ship.rect = g.ship.surf.get_rect()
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
    keypress.handle(pressed_keys)       
    ship.updateShip(pressed_keys)
    g.score += 1
    score_surface = g.font.render(f"Score: {g.score}", False, (255, 255, 255))
    state_surface = g.font.render(f"State: {g.state}", False, (255, 255, 255))
    my_font = pygame.font.SysFont('Times New Roman', 48)   
    text_surface = my_font.render("Game Over!", False, (255, 0, 0), (0, 0, 0))
    final_score_surface = my_font.render(f"Final Score: {g.score}", False, (255, 255, 255), (0, 0, 0))
    g.screen.fill((0, 0, 0))
    pygame.draw.rect(g.screen, "blue", (0, g.central, g.SCREEN_WIDTH, 4))
    pygame.display.update()

    if pygame.sprite.spritecollideany(g.ship, g.enemies):
        g.ship.kill()
        g.running = False               
        g.screen.blit(text_surface, (g.SCREEN_WIDTH // 3, g.SCREEN_HEIGHT // 3))
        g.screen.blit(final_score_surface, (g.SCREEN_WIDTH // 3 - 50, g.SCREEN_HEIGHT // 3 + 60))
        g.there_is_message = True
    
    for entity in g.all_sprites:
        g.screen.blit(entity.surf, entity.rect)
    
    g.screen.blit(score_surface, (10, 10))
    g.screen.blit(state_surface, (450, 10))

    if g.freeze_timer > 0:
        freeze_surface = g.font.render(f"FREEZE: {g.freeze_timer // 30 + 1}s", False, (0, 255, 255))
        g.screen.blit(freeze_surface, (10, 50))

    pygame.display.flip()

    if g.there_is_message:
        pygame.time.wait(2000)
    pygame.time.Clock().tick(30)

pygame.quit()