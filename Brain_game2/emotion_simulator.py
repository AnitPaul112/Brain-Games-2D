
import pygame
import sys
import random
import os
import math

# Initialize Pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Surreal Emotion World')

# Fonts
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 60)

# Surreal scenarios
scenarios = [
    "You wake up and your room is floating in the sky. What do you feel?",
    "A tree starts singing your favorite song. How do you react?",
    "The colors of the world suddenly invert. Your emotion?",
    "You find a door in the middle of a lake. What do you feel?",
    "Gravity reverses for a moment. How do you respond?",
    "You see your reflection wink at you. How do you feel?",
    "A rainbow grows out of your hand. What is your emotion?",
    "You hear laughter coming from the clouds. How do you react?",
    "A clock starts ticking backwards. What do you feel?",
    "You find a staircase that leads nowhere. Your emotion?",
    "You open a book and the words fly away. How do you react?",
    "Your shadow starts dancing on its own. What do you feel?",
    "You taste music in the air. What is your emotion?",
    "A cat speaks to you in riddles. How do you respond?",
    "You walk through a mirror into another world. Your emotion?",
    "Rain falls upward into the sky. How do you react?",
    "You find a key that unlocks nothing. What do you feel?",
    "The sun and moon swap places. Your emotion?",
    "You shrink to the size of an ant. How do you feel?",
    "A river flows with glowing paint. What is your emotion?",
    "You hear your name whispered by the wind. How do you react?",
    "You see a door in the clouds. What do you feel?",
    "Your footsteps echo with laughter. Your emotion?",
    "You find a clock with no hands. How do you feel?",
    "A tree grows upside down. What is your emotion?",
    "You see a rainbow at night. How do you react?",
    "You find a letter addressed to you from the future. What do you feel?",
    "You walk on a path of floating stones. Your emotion?",
    "You see a fish swimming through the air. How do you feel?",
    "You find a staircase that spirals into the clouds. What is your emotion?",
    "You hear music coming from the stars. How do you react?",
    "You see a flower blooming in the snow. What do you feel?",
    "You find a window that shows another world. Your emotion?",
    "You see a mountain floating above the ground. How do you feel?",
    "You find a pen that writes by itself. What is your emotion?",
    "You see a city made of glass. How do you react?",
    "You find a map with moving roads. What do you feel?",
    "You see a bird with rainbow feathers. Your emotion?",
    "You find a door that leads to yesterday. How do you feel?",
    "You see a tree with glowing leaves. What is your emotion?",
    "You find a mirror that shows your dreams. How do you react?",
    "You see a cloud shaped like a dragon. What do you feel?",
    "You find a clock that ticks in reverse. Your emotion?",
    "You see a river of stars. How do you feel?",
    "You find a book that tells your future. What is your emotion?",
    "You see a staircase that leads underground. How do you react?",
    "You find a door that opens to the ocean. What do you feel?",
    "You see a rainbow that circles the moon. Your emotion?",
    "You find a key that glows in the dark. How do you feel?",
    "You see a flower that sings. What is your emotion?",
    "You find a window that rains colors. How do you react?",
    "You see a mountain that moves. What do you feel?",
    "You find a pen that draws by itself. Your emotion?",
    "You see a city floating in the sky. How do you feel?",
    "You find a map that changes every time you look. What is your emotion?",
    "You see a bird that speaks your thoughts. How do you react?",
    "You find a door that leads to your memories. What do you feel?",
    "You see a tree that grows upside down. Your emotion?",
    "You find a mirror that shows your past. How do you feel?",
    "You see a cloud that rains light. What is your emotion?",
    "You find a clock that never stops. How do you react?",
    "You see a river that flows with time. What do you feel?",
    "You find a book that erases itself. Your emotion?",
    "You see a staircase that floats. How do you feel?",
    "You find a window that shows the stars. What is your emotion?",
    "You see a mountain that glows at night. How do you react?",
    "You find a pen that writes music. What do you feel?",
    "You see a city that disappears at dawn. Your emotion?",
    "You find a map that leads to nowhere. How do you feel?",
    "You see a bird that glows in the dark. What is your emotion?",
    "You find a door that opens to the stars. How do you react?",
    "You see a tree that grows crystals. What do you feel?",
    "You find a mirror that shows your wishes. Your emotion?",
    "You see a cloud that changes shape. How do you feel?",
    "You find a clock that chimes with colors. What is your emotion?",
    "You see a river that sings. How do you react?",
    "You find a book that glows. What do you feel?",
    "You see a staircase that spins. Your emotion?",
    "You find a window that shows your heart. How do you feel?",
    "You see a mountain that breathes. What is your emotion?",
    "You find a pen that draws dreams. How do you react?",
    "You see a city that floats on water. What do you feel?",
    "You find a map that leads to dreams. Your emotion?",
    "You see a bird that changes color. How do you feel?",
    "You find a door that opens to music. What is your emotion?",
    "You see a tree that grows books. How do you react?",
    "You find a mirror that shows your fears. What do you feel?",
    "You see a cloud that rains music. Your emotion?",
    "You find a clock that runs on laughter. How do you feel?",
    "You see a river that glows at night. What is your emotion?",
    "You find a book that changes its story. How do you react?",
    "You see a staircase that leads to the sky. What do you feel?",
    "You find a window that shows your future. Your emotion?",
    "You see a mountain that sings. How do you feel?",
    "You find a pen that writes your thoughts. What is your emotion?",
    "You see a city that never sleeps. How do you react?",
    "You find a map that leads to yourself. What do you feel?",
    "You see a bird that flies backward. Your emotion?",
    "You find a door that opens to silence. How do you feel?",
    "You see a tree that grows clocks. What is your emotion?",
    "You find a mirror that shows the world. How do you react?",
    "You see a cloud that glows. What do you feel?",
    "You find a clock that runs on dreams. Your emotion?",
    "You see a river that flows with light. How do you feel?",
    "You find a book that never ends. What is your emotion?",
    "You see a staircase that leads to nowhere and everywhere. How do you react?"
]
emotions = ['Happy', 'Sad', 'Angry', 'Calm']

# Emotion effects: color, sound freq, shape
emotion_effects = {
    'Happy':   {'color': (255, 255, 100), 'shape': 'circle', 'freq': 880},
    'Sad':     {'color': (100, 100, 255), 'shape': 'wave',   'freq': 220},
    'Angry':   {'color': (255, 80, 80),   'shape': 'zigzag', 'freq': 440},
    'Calm':    {'color': (180, 255, 200), 'shape': 'cloud',  'freq': 330}
}

# Competition mode: score and timer
NUM_ROUNDS = 5
TIME_LIMIT = 7  # seconds per scenario
LEADERBOARD_FILE = "leaderboard.txt"

score = 0
rounds_played = 0

# Select 5 unique random scenarios for the game session
selected_scenarios = random.sample(scenarios, NUM_ROUNDS)
used_indices = set()

clock = pygame.time.Clock()

def draw_timer_bar(time_left, total_time):
    bar_width = int((time_left / total_time) * 600)
    pygame.draw.rect(screen, (255, 200, 0), (100, 550, bar_width, 20))

def load_leaderboard():
    if not os.path.exists(LEADERBOARD_FILE):
        return []
    with open(LEADERBOARD_FILE, 'r') as f:
        lines = f.readlines()
    entries = []
    for line in lines:
        parts = line.strip().split(',')
        if len(parts) == 2:
            entries.append((parts[0], int(parts[1])))
    return entries

def save_leaderboard(entries):
    with open(LEADERBOARD_FILE, 'w') as f:
        for name, s in entries:
            f.write(f"{name},{s}\n")

def insert_score(entries, name, score):
    entries.append((name, score))
    entries.sort(key=lambda x: x[1], reverse=True)
    return entries[:5]  # keep top 5

def draw_leaderboard(entries):
    title = big_font.render("Leaderboard", True, (255,255,0))
    screen.blit(title, (270, 80))
    for i, (name, s) in enumerate(entries):
        entry = font.render(f"{i+1}. {name} - {s}", True, (255,255,255))
        screen.blit(entry, (250, 160 + i*50))

def get_name_input():
    name = ""
    input_active = True
    while input_active:
        screen.fill((30,30,30))
        prompt = font.render("New High Score! Enter your name:", True, (255,255,0))
        screen.blit(prompt, (120, 200))
        name_surf = big_font.render(name + "_", True, (0,255,128))
        screen.blit(name_surf, (250, 270))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and name:
                    input_active = False
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif event.unicode.isalnum() and len(name) < 10:
                    name += event.unicode
    return name

def draw_effect(emotion):
    effect = emotion_effects[emotion]
    color = effect['color']
    shape = effect['shape']
    screen.fill(color)
    if emotion == 'Happy':
        # Sunbursts
        center = (WIDTH//2, HEIGHT//2)
        for i in range(16):
            angle = i * (2 * math.pi / 16)
            x = int(center[0] + 200 * math.cos(angle))
            y = int(center[1] + 200 * math.sin(angle))
            pygame.draw.line(screen, (255,255,0), center, (x, y), 8)
        # Sparkles
        for _ in range(30):
            x = random.randint(100, 700)
            y = random.randint(150, 500)
            pygame.draw.circle(screen, (255,255,random.randint(100,255)), (x, y), random.randint(2, 7))
        # Central happy face
        pygame.draw.circle(screen, (255,255,100), center, 80)
        pygame.draw.circle(screen, (0,0,0), (center[0]-30, center[1]-20), 10)
        pygame.draw.circle(screen, (0,0,0), (center[0]+30, center[1]-20), 10)
        pygame.draw.arc(screen, (0,0,0), (center[0]-40, center[1]-10, 80, 50), math.pi/8, math.pi-math.pi/8, 5)
    elif emotion == 'Sad':
        # Blue wavy background
        for y in range(200, 500, 20):
            points = [(x, int(y + 20 * math.sin(x/40 + pygame.time.get_ticks()/500))) for x in range(100, 700, 10)]
            pygame.draw.lines(screen, (100,100,255), False, points, 4)
        # Raindrops
        for _ in range(25):
            x = random.randint(120, 680)
            y = random.randint(220, 480)
            pygame.draw.ellipse(screen, (180,180,255), (x, y, 8, 18))
        # Sad face
        pygame.draw.circle(screen, (100,100,255), (WIDTH//2, HEIGHT//2), 70)
        pygame.draw.circle(screen, (0,0,0), (WIDTH//2-25, HEIGHT//2-15), 8)
        pygame.draw.circle(screen, (0,0,0), (WIDTH//2+25, HEIGHT//2-15), 8)
        pygame.draw.arc(screen, (0,0,0), (WIDTH//2-30, HEIGHT//2+10, 60, 30), math.pi, 2*math.pi, 4)
    elif emotion == 'Angry':
        # Red flashes
        for _ in range(8):
            x1 = random.randint(100, 700)
            y1 = random.randint(200, 500)
            x2 = x1 + random.randint(-40, 40)
            y2 = y1 + random.randint(-40, 40)
            pygame.draw.line(screen, (255,random.randint(0,100),random.randint(0,100)), (x1, y1), (x2, y2), 10)
        # Lightning bolts
        for _ in range(3):
            x = random.randint(200, 600)
            y = 220
            points = [(x, y)]
            for i in range(6):
                x += random.randint(-30, 30)
                y += 40
                points.append((x, y))
            pygame.draw.lines(screen, (255,255,0), False, points, 6)
        # Angry face
        pygame.draw.circle(screen, (255,80,80), (WIDTH//2, HEIGHT//2), 75)
        pygame.draw.circle(screen, (0,0,0), (WIDTH//2-28, HEIGHT//2-20), 10)
        pygame.draw.circle(screen, (0,0,0), (WIDTH//2+28, HEIGHT//2-20), 10)
        pygame.draw.arc(screen, (0,0,0), (WIDTH//2-35, HEIGHT//2+10, 70, 40), math.pi, 2*math.pi, 6)
        pygame.draw.line(screen, (0,0,0), (WIDTH//2-40, HEIGHT//2-40), (WIDTH//2-10, HEIGHT//2-25), 4)
        pygame.draw.line(screen, (0,0,0), (WIDTH//2+40, HEIGHT//2-40), (WIDTH//2+10, HEIGHT//2-25), 4)
    elif emotion == 'Calm':
        # Soft blue-green background
        for _ in range(10):
            x = random.randint(100, 700)
            y = random.randint(200, 400)
            for i in range(5):
                pygame.draw.ellipse(screen, (200,255,220, 120), (x+i*20, y+random.randint(-10,10), 60, 40))
        # Drifting clouds
        for _ in range(5):
            cx = random.randint(150, 650)
            cy = random.randint(220, 350)
            for i in range(4):
                pygame.draw.ellipse(screen, (220,255,240), (cx+i*25, cy+random.randint(-8,8), 70, 40))
        # Calm face
        pygame.draw.circle(screen, (180,255,200), (WIDTH//2, HEIGHT//2), 70)
        pygame.draw.circle(screen, (0,80,60), (WIDTH//2-22, HEIGHT//2-10), 8)
        pygame.draw.circle(screen, (0,80,60), (WIDTH//2+22, HEIGHT//2-10), 8)
        pygame.draw.arc(screen, (0,80,60), (WIDTH//2-25, HEIGHT//2+10, 50, 25), math.pi/8, math.pi-math.pi/8, 4)

running = True
selected = 0
show_effect = False
chosen_emotion = None
effect_timer = 0
scenario_idx = None
time_left = TIME_LIMIT
show_score = False
show_leaderboard = False
leaderboard_entries = load_leaderboard()
name_entered = False


while running:
    screen.fill((30, 30, 30))
    if show_leaderboard:
        draw_leaderboard(leaderboard_entries)
        info_text = font.render("Press ESC to quit", True, (200,200,200))
        screen.blit(info_text, (250, 480))
    elif show_score:
        score_text = big_font.render(f"Your Score: {score}", True, (255,255,0))
        screen.blit(score_text, (220, 200))
        if not name_entered and (len(leaderboard_entries) < 5 or score > leaderboard_entries[-1][1]):
            pygame.display.flip()
            name = get_name_input()
            leaderboard_entries = insert_score(leaderboard_entries, name, score)
            save_leaderboard(leaderboard_entries)
            name_entered = True
        info_text = font.render("Press L for leaderboard or ESC to quit", True, (200,200,200))
        screen.blit(info_text, (120, 300))
    elif not show_effect:
        if scenario_idx is None:
            if rounds_played < NUM_ROUNDS:
                scenario_idx = rounds_played
                scenario = selected_scenarios[scenario_idx]
                time_left = TIME_LIMIT
        scenario_surf = font.render(scenario, True, (255,255,255))
        screen.blit(scenario_surf, (50, 50))
        for i, emotion in enumerate(emotions):
            color = (0, 255, 128) if i == selected else (200, 200, 200)
            emotion_surf = big_font.render(emotion, True, color)
            screen.blit(emotion_surf, (120, 180 + i * 80))
        draw_timer_bar(time_left, TIME_LIMIT)
    else:
        draw_effect(chosen_emotion)
        effect_text = big_font.render(f"You feel {chosen_emotion}!", True, (0,0,0))
        screen.blit(effect_text, (180, 80))
        effect_timer -= clock.get_time()
        if effect_timer <= 0:
            rounds_played += 1
            if rounds_played >= NUM_ROUNDS:
                show_score = True
            show_effect = False
            chosen_emotion = None
            effect_timer = 0
            scenario_idx = None
    pygame.display.flip()
    dt = clock.tick(60) / 1000.0
    if not show_effect and not show_score and not show_leaderboard:
        time_left -= dt
        if time_left <= 0:
            show_effect = True
            chosen_emotion = 'Sad'
            effect_timer = 1200
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if show_leaderboard and event.key == pygame.K_ESCAPE:
                running = False
            elif show_score:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_l:
                    show_leaderboard = True
            elif not show_effect and not show_score and not show_leaderboard:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(emotions)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(emotions)
                elif event.key == pygame.K_RETURN:
                    chosen_emotion = emotions[selected]
                    round_score = int(30 + 70 * (time_left / TIME_LIMIT))
                    score += round_score
                    show_effect = True
                    effect_timer = 1200
pygame.quit()
sys.exit()


import pygame
import sys
import random
import os


# Competition mode: score and timer
NUM_ROUNDS = 5
TIME_LIMIT = 7  # seconds per scenario
LEADERBOARD_FILE = "leaderboard.txt"

score = 0
rounds_played = 0
used_indices = set()

clock = pygame.time.Clock()

def draw_timer_bar(time_left, total_time):
    bar_width = int((time_left / total_time) * 600)
    pygame.draw.rect(screen, (255, 200, 0), (100, 550, bar_width, 20))

def load_leaderboard():
    if not os.path.exists(LEADERBOARD_FILE):
        return []
    with open(LEADERBOARD_FILE, 'r') as f:
        lines = f.readlines()
    entries = []
    for line in lines:
        parts = line.strip().split(',')
        if len(parts) == 2:
            entries.append((parts[0], int(parts[1])))
    return entries

def save_leaderboard(entries):
    with open(LEADERBOARD_FILE, 'w') as f:
        for name, s in entries:
            f.write(f"{name},{s}\n")

def insert_score(entries, name, score):
    entries.append((name, score))
    entries.sort(key=lambda x: x[1], reverse=True)
    return entries[:5]  # keep top 5

def draw_leaderboard(entries):
    title = big_font.render("Leaderboard", True, (255,255,0))
    screen.blit(title, (270, 80))
    for i, (name, s) in enumerate(entries):
        entry = font.render(f"{i+1}. {name} - {s}", True, (255,255,255))
        screen.blit(entry, (250, 160 + i*50))

def get_name_input():
    name = ""
    input_active = True
    while input_active:
        screen.fill((30,30,30))
        prompt = font.render("New High Score! Enter your name:", True, (255,255,0))
        screen.blit(prompt, (120, 200))
        name_surf = big_font.render(name + "_", True, (0,255,128))
        screen.blit(name_surf, (250, 270))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and name:
                    input_active = False
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif event.unicode.isalnum() and len(name) < 10:
                    name += event.unicode
    return name

running = True
selected = 0
show_effect = False
chosen_emotion = None
effect_timer = 0
scenario_idx = None
time_left = TIME_LIMIT
show_score = False
show_leaderboard = False
leaderboard_entries = load_leaderboard()
name_entered = False

while running:
    screen.fill((30, 30, 30))
    if show_leaderboard:
        draw_leaderboard(leaderboard_entries)
        info_text = font.render("Press ESC to quit", True, (200,200,200))
        screen.blit(info_text, (250, 480))
    elif show_score:
        # Show final score
        score_text = big_font.render(f"Your Score: {score}", True, (255,255,0))
        screen.blit(score_text, (220, 200))
        # Check if high score
        if not name_entered and (len(leaderboard_entries) < 5 or score > leaderboard_entries[-1][1]):
            pygame.display.flip()
            name = get_name_input()
            leaderboard_entries = insert_score(leaderboard_entries, name, score)
            save_leaderboard(leaderboard_entries)
            name_entered = True
        info_text = font.render("Press L for leaderboard or ESC to quit", True, (200,200,200))
        screen.blit(info_text, (120, 300))
    elif not show_effect:
        # Pick a new scenario if needed
        if scenario_idx is None:
            while True:
                idx = random.randint(0, len(scenarios)-1)
                if idx not in used_indices:
                    used_indices.add(idx)
                    scenario_idx = idx
                    break
            scenario = scenarios[scenario_idx]
            time_left = TIME_LIMIT
        # Draw scenario
        scenario_surf = font.render(scenario, True, (255,255,255))
        screen.blit(scenario_surf, (50, 50))
        # Draw emotion choices
        for i, emotion in enumerate(emotions):
            color = (0, 255, 128) if i == selected else (200, 200, 200)
            emotion_surf = big_font.render(emotion, True, color)
            screen.blit(emotion_surf, (120, 180 + i * 80))
        # Draw timer bar
        draw_timer_bar(time_left, TIME_LIMIT)
    else:
        # Show surreal effect
        draw_effect(chosen_emotion)
        effect_text = big_font.render(f"You feel {chosen_emotion}!", True, (0,0,0))
        screen.blit(effect_text, (180, 80))
        effect_timer -= clock.get_time()
        if effect_timer <= 0:
            rounds_played += 1
            if rounds_played >= NUM_ROUNDS:
                show_score = True
            show_effect = False
            chosen_emotion = None
            effect_timer = 0
            scenario_idx = None

    pygame.display.flip()

    dt = clock.tick(60) / 1000.0
    if not show_effect and not show_score and not show_leaderboard:
        time_left -= dt
        if time_left <= 0:
            # Timeout: no points, move to next round
            show_effect = True
            chosen_emotion = 'Sad'  # default for timeout
            effect_timer = 1200

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if show_leaderboard and event.key == pygame.K_ESCAPE:
                running = False
            elif show_score:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_l:
                    show_leaderboard = True
            elif not show_effect and not show_score and not show_leaderboard:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(emotions)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(emotions)
                elif event.key == pygame.K_RETURN:
                    chosen_emotion = emotions[selected]
                    # Score: faster = more points (max 100 per round)
                    round_score = int(30 + 70 * (time_left / TIME_LIMIT))
                    score += round_score
                    show_effect = True
                    effect_timer = 1200

pygame.quit()
sys.exit()

