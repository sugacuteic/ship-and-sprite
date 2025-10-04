import pygame, os, pyautogui, random
pygame.font.init()
pygame.mixer.init() #mixer is used for sound
print(pyautogui.size())
WIDTH, HEIGHT = pyautogui.size()
sw, sh = WIDTH // 12, HEIGHT // 12
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("sprite")

#data abstraction  - hiding the data
#encapsulation - putting it into a capsule
#inheritance - creating a class and accessing the properties of it
#polymorphism - same name of a function, numbrr parameters is different

#class for cat
class Cat(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.img = pygame.transform.scale(pygame.image.load("cat.png"), (50,50))
        self.rect = self.img.get_rect()
    def update(self, keys):
        if keys[pygame.K_UP]:
            self.rect.move_ip(0,-5)
        if self.rect.top < 0:
            self.rect.top = 0

group = pygame.sprite.Group()


    