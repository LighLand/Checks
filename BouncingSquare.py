import pygame
import random
pygame.init()

SpriteColorChangeEvent = pygame.USEREVENT + 1
BackgroundColorChangeEvent = pygame.USEREVENT + 2

BLUE = pygame.Color('blue')
RED = pygame.Color('red')
WHITE = pygame.Color('white')
BLACK = pygame.Color('black')
YELLOW = pygame.Color('yellow')
GREEN = pygame.Color('green')
SpriteCOLORS = [BLUE,BLACK,GREEN]
BackgroundCOLORS = [RED,WHITE,YELLOW]

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1, 1]), random.choice([-1,1])]

    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False
        if self.rect.left <= 0 or self.rect.right >= 500:
            boundary_hit = True
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            boundary_hit = True

        if boundary_hit:
            pygame.event.post(pygame.event.Event(SpriteColorChangeEvent))
            pygame.event.post(pygame.event.Event(BackgroundColorChangeEvent))

    def change_color(self):
        self.image.fill(random.choice(SpriteCOLORS))
        
def bg_change():
        global bg_color
        bg_color = random.choice(BackgroundCOLORS)

allsprites = pygame.sprite.Group()
spl = Sprite(WHITE, 20, 30)
spl.rect.x = random.randint(0, 500)
spl.rect.y = random.randint(0, 400)
allsprites.add(spl)
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Bouncing Square")
bg_color = BLUE
screen.fill(bg_color)

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == SpriteColorChangeEvent:
            spl.change_color()
        elif event.type == BackgroundColorChangeEvent:
            bg_change()

    allsprites.update()
    screen.fill(bg_color)
    allsprites.draw(screen)
    pygame.display.flip()
    clock.tick(240)

pygame.quit()