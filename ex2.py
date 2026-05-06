from pygame import *
window = display.set_mode((700,500))
display.set_caption("Maze Game")
background = transform.scale(image.load("maze.jpg"),(700,500))
class GameSprite(sprite.Sprite):
    def __init__(self,player_image,player_x,player_y,player_speed):
        self,player = transform.scale(image.load(player_image),(65,65))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        def display_sprites(self):
            window.blit(self.image,self.rect)
person1=GameSprite("person1.png",0,0,6.7)
game = True
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

display.update