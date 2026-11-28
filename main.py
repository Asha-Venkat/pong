import sys, pygame
import random
import os
import math

os.environ['SDL_AUDIODRIVER'] = 'dsp'

import pygame
import sys

# Set-up
pygame.init()
WIDTH, HEIGHT = 600, 400
pygame.font.init()
font = pygame.font.Font(pygame.font.get_default_font(), 36)
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))


# Score set-up
def display_score(p1=0, p2=0):
    score_text = font.render(f"{p1} {p2}", True, (255, 255, 255))
    score_rect = score_text.get_rect()
    score_rect.midtop = (300, 0)
    SCREEN.blit(score_text, score_rect)


pygame.display.set_caption("Pong")
CLOCK = pygame.time.Clock()

# Colours
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Ball set-up
ball = pygame.Rect(WIDTH // 2, HEIGHT // 2, 20, 20)
ball_dx = 4
ball_dy = 4

# Paddle setup
paddle_width = 10
paddle_height = 80
player1 = pygame.Rect(30, HEIGHT // 2 - 40, paddle_width, paddle_height)
player2 = pygame.Rect(WIDTH - 40, HEIGHT // 2 - 40, paddle_width, paddle_height)
paddle_speed = 2


# Game loop
def main():
    p1 = 0
    p2 = 0
    ball_speed_x = random.choice([2, -2])
    ball.x += ball_speed_x
    ball_speed_y = 0
    game = True
    while game:
        SCREEN.fill(BLACK)
        display_score(p1, p2)
        # Handle input
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player1.y -= paddle_speed
        if keys[pygame.K_s]:
            player1.y += paddle_speed
        if keys[pygame.K_UP]:
            player2.y -= paddle_speed
        if keys[pygame.K_DOWN]:
            player2.y += paddle_speed

        # TO DO: Keep paddles on screen
        if player1.y < 0:
            player1.y = 0
        if player1.y > 320:
            player1.y = 320
        if player2.y < 0:
            player2.y = 0
        if player2.y > 320:
            player2.y = 320

        # TO DO: Move the ball
        ball.x += ball_speed_x
        if ball.y == abs(ball.y):
            if math.floor(ball_speed_y) != 0:
                ball.y += math.floor(ball_speed_y)
            else:
                ball.y += 1
        else:
            if math.ceil(ball_speed_y) != 0:
                ball.y += math.ceil(ball_speed_y)
            else:
                ball.y -= 1
        # TO DO: Bounce off top/bottom
        if ball.top <= 0 or ball.bottom >= HEIGHT:
            ball_speed_y = -ball_speed_y
            if ball.top <= 0:
                ball.top = 1
                if math.floor(ball_speed_y) != 0:
                    ball.y += math.floor(ball_speed_y)
                else:
                    ball.y += 1
            else:
                ball.bottom = HEIGHT - 1
                if math.ceil(ball_speed_y) != 0:
                    ball.y += math.ceil(ball_speed_y)
                else:
                    ball.y -= 1

        #  This if statement decides the speed y of the ball based on where the ball hits the paddle on the screen.
        if player1.colliderect(ball):
            ball_speed_y = ((ball.y - player1.y - player1.height / 2) / 15)
        if player2.colliderect(ball):
            ball_speed_y = ((ball.y - player2.y - player2.height / 2) / 15)
        if ball_speed_y == 0:
            ball_speed_y = random.randint(-1, 1)

        # TO DO: Detect paddle collisions
        if player1.colliderect(ball) or player2.colliderect(ball):
            ball_speed_x = -1 * ball_speed_x
            ball.x += ball_speed_x
        # TO DO: Reset ball on miss
        if ball.x <= 0:
            p2 += 1
            ball.x = WIDTH // 2
            ball.y = HEIGHT // 2
            ball_speed_x = 2
            ball_speed_y = 0
            display_score(p1, p2)
        if ball.x >= 580:
            p1 += 1
            ball.x = WIDTH // 2
            ball.y = HEIGHT // 2
            ball_speed_x = -2
            ball_speed_y = 0
            display_score(p1, p2)
        if p1 == 10:
            game = False
            print("")
            print("Player 1 won.")
            print(f"The final score was {p1}-{p2}.")
        if p2 == 10:
            game = False
            print("")
            print("Player 2 won.")
            print(f"The final score was {p1}-{p2}.")

        # Draw everything
        pygame.draw.rect(SCREEN, WHITE, player1)
        pygame.draw.rect(SCREEN, WHITE, player2)
        pygame.draw.ellipse(SCREEN, WHITE, ball)
        pygame.draw.aaline(SCREEN, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        pygame.display.flip()
        CLOCK.tick(60)


main()