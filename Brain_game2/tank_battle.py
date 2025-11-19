import pygame
import sys
import random
import math

# Initialize Pygame
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Tank Battle')
clock = pygame.time.Clock()


# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
YELLOW = (255, 255, 0)
BROWN = (120, 72, 0)
GREY = (120, 120, 120)
ORANGE = (255, 140, 0)


# Tank settings
TANK_SIZE = 40
TANK_SPEED = 5
BULLET_SPEED = 10
ENEMY_SPEED = 2
PLAYER_MAX_HEALTH = 5

bullets = []

# Player tank
player = pygame.Rect(WIDTH//2, HEIGHT-60, TANK_SIZE, TANK_SIZE)
player_dir = 'UP'
bullets = []
player_health = PLAYER_MAX_HEALTH
hit_flash_timer = 0

# Enemy tanks
enemies = []
enemy_states = []  # Each: {'rect': Rect, 'zigzag': float, 'dir': int, 'destroyed': bool, 'debris': int}
ENEMY_START_COUNT = 5
current_wave = 1
ENEMY_WAVE_INC = 2
ENEMY_SPEED_BASE = 2
def spawn_enemies(wave):
    enemies.clear()
    enemy_states.clear()
    for _ in range(ENEMY_START_COUNT + (wave-1)*ENEMY_WAVE_INC):
        x = random.randint(0, WIDTH-TANK_SIZE)
        y = random.randint(0, HEIGHT//2)
        rect = pygame.Rect(x, y, TANK_SIZE, TANK_SIZE)
        enemies.append(rect)
        enemy_states.append({'rect': rect, 'zigzag': random.uniform(0, math.pi*2), 'dir': random.choice([-1,1]), 'destroyed': False, 'debris': 0})
spawn_enemies(current_wave)

enemy_bullets = []
explosions = []  # Each: {'pos': (x, y), 'timer': int}

score = 0
font = pygame.font.SysFont(None, 36)


def draw_background():
    screen.fill(BROWN)
    # Draw craters
    for _ in range(20):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        pygame.draw.ellipse(screen, GREY, (x, y, random.randint(20, 60), random.randint(10, 30)), 0)
    # Draw some barbed wire
    for i in range(5):
        y = random.randint(100, HEIGHT-100)
        pygame.draw.line(screen, BLACK, (0, y), (WIDTH, y), 2)
        for x in range(0, WIDTH, 40):
            pygame.draw.line(screen, BLACK, (x, y-5), (x+10, y+5), 2)
            pygame.draw.line(screen, BLACK, (x+10, y+5), (x+20, y-5), 2)
    # Random battlefield explosions
    for _ in range(3):
        if random.random() < 0.1:
            ex = random.randint(0, WIDTH)
            ey = random.randint(0, HEIGHT)
            pygame.draw.circle(screen, ORANGE, (ex, ey), random.randint(10, 30))
            pygame.draw.circle(screen, YELLOW, (ex, ey), random.randint(5, 15), 2)

def draw_tank(rect, color, direction, detail=True, destroyed=False, debris=0):
    if destroyed:
        # Draw tank debris
        for i in range(3):
            pygame.draw.rect(screen, GREY, (rect.left+random.randint(0,TANK_SIZE-10), rect.top+random.randint(0,TANK_SIZE-10), 10, 6))
        if debris > 0:
            pygame.draw.circle(screen, ORANGE, rect.center, 10+debris*2, 2)
        return
    # Body
    pygame.draw.rect(screen, color, rect, border_radius=8)
    # Tracks
    if detail:
        pygame.draw.rect(screen, GREY, (rect.left, rect.top+5, 8, TANK_SIZE-10), 0)
        pygame.draw.rect(screen, GREY, (rect.right-8, rect.top+5, 8, TANK_SIZE-10), 0)
    # Turret
    turret = pygame.Rect(rect.centerx-8, rect.centery-8, 16, 16)
    pygame.draw.ellipse(screen, BLACK, turret)
    # Barrel
    if direction == 'UP':
        pygame.draw.line(screen, BLACK, turret.center, (rect.centerx, rect.top-15), 6)
    elif direction == 'DOWN':
        pygame.draw.line(screen, BLACK, turret.center, (rect.centerx, rect.bottom+15), 6)
    elif direction == 'LEFT':
        pygame.draw.line(screen, BLACK, turret.center, (rect.left-15, rect.centery), 6)
    elif direction == 'RIGHT':
        pygame.draw.line(screen, BLACK, turret.center, (rect.right+15, rect.centery), 6)

def draw_explosions():
    for exp in explosions[:]:
        pygame.draw.circle(screen, ORANGE, exp['pos'], 30-exp['timer']*3)
        pygame.draw.circle(screen, YELLOW, exp['pos'], 15-exp['timer']*1, 2)
        exp['timer'] += 1
        if exp['timer'] > 8:
            explosions.remove(exp)

def draw_health_bar():
    for i in range(PLAYER_MAX_HEALTH):
        color = RED if i >= player_health else GREEN
        pygame.draw.rect(screen, color, (WIDTH-160+i*30, 10, 24, 24), 0, border_radius=6)
    health_text = font.render("Health", True, WHITE)
    screen.blit(health_text, (WIDTH-250, 10))

def move_enemies():
    for i, enemy in enumerate(enemies):
        state = enemy_states[i]
        if not state['destroyed']:
            # Zig-zag movement
            zigzag = int(20 * math.sin(pygame.time.get_ticks()/400 + state['zigzag']))
            dx = state['dir'] * zigzag
            speed = ENEMY_SPEED_BASE + current_wave-1
            enemy.move_ip(dx//20, speed)
            # Bounce off sides
            if enemy.left < 0 or enemy.right > WIDTH:
                state['dir'] *= -1
            if enemy.centery > HEIGHT:
                enemy.y = 0
                enemy.x = random.randint(0, WIDTH-TANK_SIZE)
            # Enemy shooting
            if random.random() < 0.01 + 0.002*current_wave:
                enemy_bullets.append({'rect': pygame.Rect(enemy.centerx-4, enemy.bottom, 8, 16), 'dir': 'DOWN'})
        else:
            # Debris animation
            if state['debris'] < 5:
                state['debris'] += 1


def draw():
    draw_background()
    draw_tank(player, GREEN, player_dir)
    for bullet in bullets:
        pygame.draw.rect(screen, YELLOW, bullet)
    for i, enemy in enumerate(enemies):
        state = enemy_states[i]
        draw_tank(enemy, RED, 'DOWN', detail=True, destroyed=state['destroyed'], debris=state['debris'])
    for eb in enemy_bullets:
        pygame.draw.rect(screen, WHITE, eb['rect'])
    draw_explosions()
    draw_health_bar()
    score_text = font.render(f"Score: {score}  Wave: {current_wave}", True, WHITE)
    screen.blit(score_text, (10, 10))
    if hit_flash_timer > 0:
        s = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        s.fill((255,0,0, 80))
        screen.blit(s, (0,0))
    pygame.display.flip()

game_over = False
while not game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.move_ip(-TANK_SPEED, 0)
        player_dir = 'LEFT'
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.move_ip(TANK_SPEED, 0)
        player_dir = 'RIGHT'
    if keys[pygame.K_UP] and player.top > 0:
        player.move_ip(0, -TANK_SPEED)
        player_dir = 'UP'
    if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
        player.move_ip(0, TANK_SPEED)
        player_dir = 'DOWN'
    if keys[pygame.K_SPACE]:
        if len(bullets) < 3:
            if player_dir == 'UP':
                bullets.append(pygame.Rect(player.centerx-4, player.top-16, 8, 16))
            elif player_dir == 'DOWN':
                bullets.append(pygame.Rect(player.centerx-4, player.bottom, 8, 16))
            elif player_dir == 'LEFT':
                bullets.append(pygame.Rect(player.left-16, player.centery-4, 16, 8))
            elif player_dir == 'RIGHT':
                bullets.append(pygame.Rect(player.right, player.centery-4, 16, 8))
    # Move bullets
    for bullet in bullets[:]:
        if player_dir == 'UP':
            bullet.move_ip(0, -BULLET_SPEED)
        elif player_dir == 'DOWN':
            bullet.move_ip(0, BULLET_SPEED)
        elif player_dir == 'LEFT':
            bullet.move_ip(-BULLET_SPEED, 0)
        elif player_dir == 'RIGHT':
            bullet.move_ip(BULLET_SPEED, 0)
        if not screen.get_rect().colliderect(bullet):
            bullets.remove(bullet)
    # Move enemy bullets
    for eb in enemy_bullets[:]:
        eb['rect'].move_ip(0, BULLET_SPEED)
        if not screen.get_rect().colliderect(eb['rect']):
            enemy_bullets.remove(eb)
    # Move enemies
    move_enemies()
    # Bullet collision with enemies
    for bullet in bullets[:]:
        for i, enemy in enumerate(enemies):
            state = enemy_states[i]
            if not state['destroyed'] and bullet.colliderect(enemy):
                explosions.append({'pos': enemy.center, 'timer': 0})
                state['destroyed'] = True
                state['debris'] = 0
                bullets.remove(bullet)
                score += 1
                break
    # Enemy bullet collision with player
    for eb in enemy_bullets[:]:
        if eb['rect'].colliderect(player):
            explosions.append({'pos': player.center, 'timer': 0})
            enemy_bullets.remove(eb)
            player_health -= 1
            hit_flash_timer = 8
            if player_health <= 0:
                game_over = True
    # Remove destroyed enemies after debris
    for i in reversed(range(len(enemies))):
        if enemy_states[i]['destroyed'] and enemy_states[i]['debris'] >= 5:
            del enemies[i]
            del enemy_states[i]
    # Next wave if all enemies destroyed
    if not enemies:
        current_wave += 1
        spawn_enemies(current_wave)
    if hit_flash_timer > 0:
        hit_flash_timer -= 1
    draw()
    clock.tick(60)

# Show Game Over screen with result
if player_health <= 0:
    game_over_font = pygame.font.SysFont(None, 72)
    over_text = game_over_font.render("GAME OVER", True, RED)
    result_text = font.render(f"Final Score: {score}  Wave: {current_wave}", True, WHITE)
    screen.blit(over_text, (WIDTH//2 - over_text.get_width()//2, HEIGHT//2 - 80))
    screen.blit(result_text, (WIDTH//2 - result_text.get_width()//2, HEIGHT//2))
    pygame.display.flip()
    pygame.time.wait(2500)
