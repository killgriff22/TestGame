import pygame, math

window = pygame.display.set_mode((1920,1080),pygame.FULLSCREEN)


level = pygame.Surface((1920*3,1080*2))

level.blit(pygame.image.load("-1.png"),(0,0))
level.blit(pygame.image.load("0.png"),(1920,0))
level.blit(pygame.image.load("1.png"),(1920*2,0))

player_box = pygame.Surface((100,300))
player_pos:tuple[int,int] = ((level.get_width()//2)-player_box.get_width()//2,
                             (1080-player_box.get_height()))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_ESCAPE:
                exit()
    keys = pygame.key.get_pressed()
    window.blit(level, (-player_pos[0], 0))
    pygame.display.flip()
