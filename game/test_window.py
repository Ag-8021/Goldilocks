import pygame

pygame.init()
screen = pygame.display.set_mode((640, 360))
clock = pygame.time.Clock()
x = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    x = (x + 3) % 640
    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (240, 180, 60), (x, 160, 40, 40))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()