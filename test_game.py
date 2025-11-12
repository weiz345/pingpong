import pygame
from game import Game

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Ping Pong Test")

clock = pygame.time.Clock()
FPS = 60
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

game = Game(SCREEN_WIDTH, SCREEN_HEIGHT)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Player 1: W/S/A/D
    if keys[pygame.K_w]:
        game.set_player_input(1, "up")
    elif keys[pygame.K_s]:
        game.set_player_input(1, "down")
    elif keys[pygame.K_a]:
        game.set_player_input(1, "left")
    elif keys[pygame.K_d]:
        game.set_player_input(1, "right")
    else:
        game.player1.next_input = None

    # Player 2: Arrow keys
    if keys[pygame.K_UP]:
        game.set_player_input(2, "up")
    elif keys[pygame.K_DOWN]:
        game.set_player_input(2, "down")
    elif keys[pygame.K_LEFT]:
        game.set_player_input(2, "left")
    elif keys[pygame.K_RIGHT]:
        game.set_player_input(2, "right")
    else:
        game.player2.next_input = None

    # Update logic
    game.update()
    state = game.get_state()

    # Render
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, state["player1"])
    pygame.draw.rect(screen, WHITE, state["player2"])
    pygame.draw.ellipse(screen, WHITE, state["ball"])
    pygame.draw.rect(screen, WHITE, state["obstacle1"])
    pygame.draw.rect(screen, WHITE, state["obstacle2"])
    pygame.draw.line(screen, WHITE,
                     (SCREEN_WIDTH // 2, 0),
                     (SCREEN_WIDTH // 2, SCREEN_HEIGHT), 2)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
