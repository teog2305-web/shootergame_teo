from pygame import *

window= display.set_mode((700,500))
display.set_caption("sobolani school")
background=transform.scale(image.load("images.jpg"),(700,500))
window.blit(background,(0,0))

x1=100
y1=300
x2=300
y2=300
sprite=transform.scale(image.load("dog.png"),(100,100))
sprite2=transform.scale(image.load("cat.png"),(100,100))



clock = time.Clock()
fps=70
clock.tick(fps)

game = True
while game:
    window.blit(background,(0,0))
    window.blit(sprite,(x1,y1))
    window.blit(sprite2,(x2,y2))
    keys_pressed=key.get_pressed()
    if keys_pressed[K_LEFT]and x2-5 >= 50:
        x2 -= 5
    if keys_pressed[K_RIGHT]and x2+5 <= 550:
        x2 += 5
    if keys_pressed[K_UP]and y2-5 >= 50:
        y2 -= 5
    if keys_pressed[K_DOWN]and y2+5 <= 350:
        y2 += 5

    if keys_pressed[K_a]and x1-5 >= 50:
        x1 -= 5
    if keys_pressed[K_d]and x1+5 <= 550:
        x1 += 5
    if keys_pressed[K_w]and y1-5 >= 50:
        y1 -= 5
    if keys_pressed[K_s]and y1+5 <= 350:
        y1 += 5

    for e in event.get():
        if e.type == QUIT:
            game = False
    display.update()
    clock.tick(fps)

