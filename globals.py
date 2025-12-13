import pygame

score = state = superporition = h_pressed = SCREEN_WIDTH = SCREEN_HEIGHT = screen = central = there_is_message = running = space_pressed = f_pressed = r_pressed = x_pressed = stateZero = freeze_timer = FREEZE_DURATION = ADDENEMY = CREATING_ENEMY_TIME_INTERVAL = Bullets = ship = all_sprites = enemies = None

def setup():
    global superporition, h_pressed, state, score, SCREEN_WIDTH, SCREEN_HEIGHT, screen, font, score_surface, central, there_is_message, running, space_pressed, f_pressed, r_pressed, x_pressed, stateZero, freeze_timer, FREEZE_DURATION, ADDENEMY, CREATING_ENEMY_TIME_INTERVAL, bullets, ship, all_sprites, enemies
    SCREEN_WIDTH = 600
    SCREEN_HEIGHT = 600
    score = 0
    screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
    font = pygame.font.SysFont('Times New Roman', 30)
    central = (SCREEN_HEIGHT / 2) - (4 / 2) # Center position minus half the height
    there_is_message = False
    running = True
    space_pressed = False
    f_pressed = False
    r_pressed = False
    superporition = False
    x_pressed = False
    h_pressed = False
    state = "|0>"
    stateZero = (state == "|0>" or state == "|+>")
    freeze_timer = 0
    FREEZE_DURATION = 60 
    ADDENEMY = pygame.USEREVENT + 1
    CREATING_ENEMY_TIME_INTERVAL = 250
    bullets = pygame.sprite.Group()
    ship = pygame.sprite.Sprite()
    all_sprites = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    return