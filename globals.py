import pygame

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
score = 0
there_is_message = False
running = True
space_pressed = False
f_pressed = False
r_pressed = False
x_pressed = False
stateZero = True
freeze_timer = 0
FREEZE_DURATION = 60 
ADDENEMY = pygame.USEREVENT + 1
CREATING_ENEMY_TIME_INTERVAL = 250
bullets = pygame.sprite.Group()
ship = pygame.sprite.Sprite()
all_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()