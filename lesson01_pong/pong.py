"""Lesson 1: Pong — the "hello world" of game programming.

You control the left paddle (W/S or the arrow keys). A simple computer
opponent controls the right paddle. First to 5 points wins.

Run it:  python pong.py

Read NOTES.md first for the concepts, then read this file top to bottom.
The structure below is the skeleton of nearly every game ever written:

    initialize
    while running:
        handle input
        update the world
        draw the world
        wait for the next frame
"""

import random
import sys

import pygame

# ---------------------------------------------------------------------------
# Constants.
#
# Games are full of "magic numbers" — sizes, speeds, colors. Naming them all
# in one place makes the game tunable: change PADDLE_SPEED or WINNING_SCORE
# and re-run to feel the difference. Tuning these values until the game feels
# good is a real discipline called "game feel".
# ---------------------------------------------------------------------------

WIDTH, HEIGHT = 800, 600          # window size in pixels
FPS = 60                          # frames per second — how often we redraw

PADDLE_W, PADDLE_H = 14, 90
PADDLE_SPEED = 6                  # pixels moved per frame
AI_SPEED = 4.5                    # the computer paddle is a bit slower — that's
                                  # the entire difficulty setting of this game

BALL_SIZE = 14
BALL_SPEED = 5                    # starting speed, pixels per frame
BALL_SPEEDUP = 1.03               # ball gets 3% faster on every paddle hit

WINNING_SCORE = 5

# Colors are (red, green, blue) tuples, each channel 0-255.
BLACK = (10, 10, 20)
WHITE = (235, 235, 235)
GRAY = (90, 90, 110)


def reset_ball(ball, direction):
    """Put the ball back in the center, moving toward `direction` (+1 = right,
    -1 = left). Returns the ball's new velocity as (vx, vy).

    Velocity is just "how far the ball moves each frame" in x and y. Movement
    in a game is nothing more than `position += velocity` once per frame.
    """
    ball.center = (WIDTH // 2, HEIGHT // 2)
    vx = BALL_SPEED * direction
    # A random vertical component so every serve is a little different.
    vy = BALL_SPEED * random.uniform(-0.6, 0.6)
    return vx, vy


def main():
    # -- Initialization: runs once, before the loop -------------------------
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Lesson 1: Pong")
    clock = pygame.time.Clock()
    font_big = pygame.font.Font(None, 90)     # None = pygame's built-in font
    font_small = pygame.font.Font(None, 36)

    # pygame.Rect is the workhorse of 2D games: a rectangle with x, y, width,
    # height, plus helpers like .centery and .colliderect(). Our paddles and
    # ball are just Rects — we draw rectangles where the Rects are.
    player = pygame.Rect(30, HEIGHT // 2 - PADDLE_H // 2, PADDLE_W, PADDLE_H)
    computer = pygame.Rect(WIDTH - 30 - PADDLE_W, HEIGHT // 2 - PADDLE_H // 2,
                           PADDLE_W, PADDLE_H)
    ball = pygame.Rect(0, 0, BALL_SIZE, BALL_SIZE)
    ball_vx, ball_vy = reset_ball(ball, direction=random.choice((-1, 1)))

    player_score = 0
    computer_score = 0

    # The "game state" pattern: one variable that says which screen we're on,
    # and the loop behaves differently depending on it. Real games have many
    # states (menu, playing, paused, cutscene...); we have three.
    state = "serve"        # "serve" -> "playing" -> "game_over"

    # -- The game loop: runs 60 times per second until the window closes ----
    running = True
    while running:

        # 1) HANDLE INPUT ---------------------------------------------------
        # Events are things that *happened* since last frame: a key went
        # down, the close button was clicked. Good for one-shot actions.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if state == "serve":
                    state = "playing"
                elif state == "game_over":
                    player_score = computer_score = 0
                    ball_vx, ball_vy = reset_ball(ball, random.choice((-1, 1)))
                    state = "serve"

        # Held keys are different from events: for continuous movement we ask
        # "is the key down *right now*?" every single frame.
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            player.y -= PADDLE_SPEED
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            player.y += PADDLE_SPEED
        # Clamp the paddle so it can't leave the screen.
        player.clamp_ip(screen.get_rect())

        # 2) UPDATE THE WORLD ----------------------------------------------
        if state == "playing":
            # Move the ball: position += velocity. That's all physics is here.
            ball.x += ball_vx
            ball.y += ball_vy

            # Bounce off the top and bottom walls by flipping the vertical
            # velocity. Flipping a sign = reversing direction.
            if ball.top <= 0 or ball.bottom >= HEIGHT:
                ball_vy = -ball_vy
                ball.clamp_ip(screen.get_rect())  # un-stick from the wall

            # Paddle collision. colliderect() is AABB collision detection:
            # "do these two axis-aligned boxes overlap?" — the simplest and
            # most common collision test in 2D games.
            for paddle in (player, computer):
                if ball.colliderect(paddle):
                    # Reverse horizontal direction and speed up slightly, so
                    # rallies get more tense the longer they last.
                    ball_vx = -ball_vx * BALL_SPEEDUP

                    # Where the ball hits the paddle controls the bounce
                    # angle: center hit = flat, edge hit = steep. This is the
                    # skill element of Pong — you aim with your paddle edges.
                    offset = (ball.centery - paddle.centery) / (PADDLE_H / 2)
                    ball_vy = BALL_SPEED * 1.2 * offset

                    # Push the ball out of the paddle so it can't collide
                    # again next frame and get stuck buzzing inside it.
                    if paddle is player:
                        ball.left = player.right
                    else:
                        ball.right = computer.left

            # The computer opponent: just drift toward the ball, capped at
            # AI_SPEED. Because it's capped slower than the ball can get, it
            # is beatable. The dead zone (> 10) stops it from jittering.
            if computer.centery < ball.centery - 10:
                computer.y += AI_SPEED
            elif computer.centery > ball.centery + 10:
                computer.y -= AI_SPEED
            computer.clamp_ip(screen.get_rect())

            # Scoring: the ball left the screen on one side.
            if ball.right < 0:
                computer_score += 1
                ball_vx, ball_vy = reset_ball(ball, direction=1)
                state = "serve"
            elif ball.left > WIDTH:
                player_score += 1
                ball_vx, ball_vy = reset_ball(ball, direction=-1)
                state = "serve"

            if player_score >= WINNING_SCORE or computer_score >= WINNING_SCORE:
                state = "game_over"

        # 3) DRAW THE WORLD -------------------------------------------------
        # Every frame we redraw *everything* from scratch: clear the screen,
        # then paint each object at its current position. Nothing "moves" on
        # screen — we just paint it somewhere slightly different each frame,
        # 60 times a second, and your eye sees motion.
        screen.fill(BLACK)

        # Center line (dashed), purely cosmetic.
        for y in range(0, HEIGHT, 30):
            pygame.draw.rect(screen, GRAY, (WIDTH // 2 - 2, y + 5, 4, 18))

        pygame.draw.rect(screen, WHITE, player)
        pygame.draw.rect(screen, WHITE, computer)
        pygame.draw.ellipse(screen, WHITE, ball)

        # Text is rendered to an image ("surface") first, then copied
        # ("blitted") onto the screen like any other image.
        score_img = font_big.render(f"{player_score}   {computer_score}",
                                    True, GRAY)
        screen.blit(score_img, score_img.get_rect(midtop=(WIDTH // 2, 20)))

        if state == "serve":
            msg = font_small.render("Press SPACE to serve", True, WHITE)
            screen.blit(msg, msg.get_rect(center=(WIDTH // 2, HEIGHT - 60)))
        elif state == "game_over":
            winner = "You win!" if player_score > computer_score else "Computer wins!"
            msg = font_big.render(winner, True, WHITE)
            screen.blit(msg, msg.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 60)))
            again = font_small.render("Press SPACE to play again", True, WHITE)
            screen.blit(again, again.get_rect(center=(WIDTH // 2, HEIGHT - 60)))

        # flip() swaps the finished frame onto the monitor. We draw to a
        # hidden buffer and flip when done, so you never see a half-drawn
        # frame (this is "double buffering").
        pygame.display.flip()

        # 4) WAIT FOR THE NEXT FRAME ---------------------------------------
        # tick(60) sleeps just long enough to hold the loop at 60 iterations
        # per second, so the game runs at the same speed on fast and slow
        # machines. Delete this line and see what happens.
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
