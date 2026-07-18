import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

# تشغيل الموسيقى فـ الخلفية
pygame.mixer.music.load('game.wav') 
pygame.mixer.music.play(-1) 
pygame.mixer.music.set_volume(0.4) 

# تعريف صوت التصادم (نفس الملف أو ملف آخر خاص بالتصادم)
crash_sound = pygame.mixer.Sound('game.wav')

SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Cyber Runner - Ilyass Kalamy")
clock = pygame.time.Clock()

avatar_img = pygame.image.load('game.png').convert_alpha()
avatar_img = pygame.transform.scale(avatar_img, (80, 150))

lanes = [150, 375, 600]
current_lane = 1
player_x = lanes[current_lane]
player_y = 400
obstacle_x = lanes[random.randint(0, 2)]
obstacle_y = -100
base_speed = 8
obstacle_speed = base_speed
score = 0
game_over = False
paused = False

running = True
while running:
    pygame.event.pump()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if game_over:
                    game_over = False
                    obstacle_y = -100
                    score = 0
                    obstacle_speed = base_speed
                    pygame.mixer.music.unpause() # إكمال الموسيقى
                else:
                    paused = not paused
                    if paused: pygame.mixer.music.pause()
                    else: pygame.mixer.music.unpause()
            
            if not game_over and not paused:
                if event.key == pygame.K_LEFT and current_lane > 0: current_lane -= 1
                if event.key == pygame.K_RIGHT and current_lane < 2: current_lane += 1
    
    if not game_over and not paused:
        player_x = lanes[current_lane]
        obstacle_y += obstacle_speed
        score += 1
        obstacle_speed = base_speed + (score // 500) 

        if obstacle_y > SCREEN_HEIGHT:
            obstacle_y = -100
            obstacle_x = lanes[random.randint(0, 2)]

        if pygame.Rect(player_x - 40, player_y, 80, 150).colliderect(pygame.Rect(obstacle_x - 30, obstacle_y, 60, 60)):
            crash_sound.play() # صوت التصادم
            game_over = True
            pygame.mixer.music.pause() # توقيف الموسيقى ملي كتخسر

    screen.fill((10, 10, 20))
    
    # الطريق
    speed_offset = (pygame.time.get_ticks() // (20 // (int(obstacle_speed/4)+1))) % 100 if not paused else 0
    for i in range(-100, SCREEN_HEIGHT, 100):
        pygame.draw.line(screen, (200, 200, 200), (375, i + speed_offset), (375, i + 50 + speed_offset), 5)
        pygame.draw.line(screen, (200, 200, 200), (600, i + speed_offset), (600, i + 50 + speed_offset), 5)

    pygame.draw.line(screen, (255, 255, 255), (750, 15), (750, 35), 4)
    pygame.draw.line(screen, (255, 255, 255), (760, 15), (760, 35), 4)

    if not game_over:
        screen.blit(avatar_img, (player_x - 40, player_y))
        pygame.draw.rect(screen, (0, 255, 255), (obstacle_x - 30, obstacle_y, 60, 60), border_radius=10)
        font = pygame.font.SysFont('Arial', 30)
        score_text = font.render(f'Score: {score}', True, (255, 255, 255))
        screen.blit(score_text, (10, 10))
        if paused:
            pause_text = font.render('PAUSED', True, (255, 255, 0))
            screen.blit(pause_text, (SCREEN_WIDTH/2 - pause_text.get_width()/2, 50))
    else:
        font_big = pygame.font.SysFont('Arial', 60, bold=True)
        text = font_big.render('GAME OVER', True, (255, 50, 50))
        screen.blit(text, text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 - 40)))
        subtext = pygame.font.SysFont('Arial', 30).render('Press Enter to Rematch', True, (0, 255, 0))
        screen.blit(subtext, subtext.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 + 20)))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()