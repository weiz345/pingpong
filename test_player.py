import pygame
from player import Player

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Player Movement Test")

clock = pygame.time.Clock()
FPS = 60

player = Player(
    x=300, y=200,
    width=15, height=80,
    speed=6,
    boundaries=((0, SCREEN_WIDTH), (0, SCREEN_HEIGHT))
)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP]:
        player.set_input("up")
    elif keys[pygame.K_DOWN]:
        player.set_input("down")
    elif keys[pygame.K_LEFT]:
        player.set_input("left")
    elif keys[pygame.K_RIGHT]:
        player.set_input("right")
    else:
        player.next_input = None

    player.move()

    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, player.get_rect())
    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()
