import pygame
import random
import sys

# ---------- SETTINGS ----------
WIDTH = 500
HEIGHT = 700
FPS = 60

GRAVITY = 0.5
JUMP = -9

PIPE_SPEED = 4
PIPE_WIDTH = 80
PIPE_GAP = 180
PIPE_SPAWN = 1500

# ---------- INIT ----------
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 48)
big_font = pygame.font.SysFont(None, 72)

# ---------- COLORS ----------
SKY = (135, 206, 235)
GREEN = (0, 180, 0)
YELLOW = (255, 230, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# ---------- BIRD ----------
bird_x = 120
bird_y = HEIGHT // 2
bird_velocity = 0
bird_size = 25


def reset():
    global bird_y, bird_velocity, pipes, score, game_over
    bird_y = HEIGHT // 2
    bird_velocity = 0
    pipes = []
    score = 0
    game_over = False


# ---------- PIPES ----------
pipes = []
score = 0
game_over = False

SPAWN_PIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWN_PIPE, PIPE_SPAWN)


def create_pipe():
    gap_y = random.randint(180, HEIGHT - 180)

    top = pygame.Rect(
        WIDTH,
        0,
        PIPE_WIDTH,
        gap_y - PIPE_GAP // 2,
    )

    bottom = pygame.Rect(
        WIDTH,
        gap_y + PIPE_GAP // 2,
        PIPE_WIDTH,
        HEIGHT,
    )

    return top, bottom, False


reset()

# ---------- GAME LOOP ----------
while True:
    clock.tick(FPS)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key in (pygame.K_SPACE, pygame.K_UP):

                if game_over:
                    reset()
                else:
                    bird_velocity = JUMP

        if event.type == SPAWN_PIPE and not game_over:
            pipes.append(create_pipe())

    if not game_over:

        bird_velocity += GRAVITY
        bird_y += bird_velocity

        bird_rect = pygame.Rect(
            bird_x,
            int(bird_y),
            bird_size,
            bird_size,
        )

        for i in range(len(pipes)):
            top, bottom, passed = pipes[i]

            top.x -= PIPE_SPEED
            bottom.x -= PIPE_SPEED

            if (
                not passed
                and top.right < bird_x
            ):
                score += 1
                pipes[i] = (
                    top,
                    bottom,
                    True,
                )

            if (
                bird_rect.colliderect(top)
                or bird_rect.colliderect(bottom)
            ):
                game_over = True

        pipes = [
            p for p in pipes
            if p[0].right > -100
        ]

        if (
            bird_y < 0
            or bird_y + bird_size > HEIGHT
        ):
            game_over = True

    # ---------- DRAW ----------
    screen.fill(SKY)

    for top, bottom, _ in pipes:
        pygame.draw.rect(
            screen,
            GREEN,
            top,
            border_radius=8,
        )

        pygame.draw.rect(
            screen,
            GREEN,
            bottom,
            border_radius=8,
        )

    pygame.draw.circle(
        screen,
        YELLOW,
        (bird_x, int(bird_y)),
        bird_size,
    )

    score_text = font.render(
        str(score),
        True,
        WHITE,
    )

    screen.blit(
        score_text,
        (WIDTH // 2 - 10, 30),
    )

    if game_over:
        over = big_font.render(
            "GAME OVER",
            True,
            BLACK,
        )

        retry = font.render(
            "Press SPACE",
            True,
            BLACK,
        )

        screen.blit(
            over,
            (
                WIDTH // 2 - over.get_width() // 2,
                250,
            ),
        )

        screen.blit(
            retry,
            (
                WIDTH // 2 - retry.get_width() // 2,
                340,
            ),
        )

    pygame.display.update()