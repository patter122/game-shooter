#Create your own shooter
from pygame import *
from random import randint
from time import time as timer
mixer.init()
mixer.music.load('fire.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')

img_back = 'galaxy.jpg'
img_hero = 'rocket.png'
img_enemy = 'ufo.png'
img_bullet = 'bullet.png'
img_ast = 'asteroid.png'

font.init()
font2 = font.Font(None, 36)

font1 = font.Font(None, 80)
win = font1.render('you win', True, (255,255,255))
lose = font1.render('you lose', True, (180,0,0))

goal = 5
score = 0
lost = 0
max_lost = 3

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        
    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)
    
class enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_height - 80)
            self.rect.y = 0
            lost = lost + 1
        

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

    
win_width = 700
win_height = 500
display.set_caption('Game Pesawat')
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load(img_back), (win_width, win_height))     
ship = player(img_hero, 5, win_height - 100, 80, 100, 10)
    
monsters = sprite.Group()
for i in range(1, 6):
    monster = enemy(img_enemy, randint(80, win_height - 80), -40, 80, 50, randint(1,5))
    monsters.add(monster)
    
asteroids = sprite.Group()
for i in range(1, 3):
    asteroid = enemy(img_ast, randint(80, win_height - 80), -40, 80, 50, randint(1,7))
    asteroids.add(asteroid)
     

bullets = sprite.Group()

    
finish = False


#Main game loop:
run = True #the flag is reset by the window close button
rel_time = False
num_fire = 0


while run:
   #"Close" button press event
    for e in event.get():
        if e.type == QUIT:
            run = False 
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 5 and rel_time == False:
                    num_fire = num_fire + 1
                    fire_sound.play()
                    ship.fire()
                if num_fire >=5 and rel_time == False:
                    last_time = timer()
                    rel_time = True
                            
    if not finish:
       #update the background
        window.blit(background,(0,0))
        
        text = font2.render("Score: " + str(score), 1, (255, 255, 255))
        window.blit(text, (10, 20))
        
        text_lose = font2.render("Missed: " + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))
       #launch sprite movements                         
        ship.update()
        monsters.update()
        bullets.update()
        asteroids.update()
       #update them in a new location in each loop iteration9
        ship.reset()
        monsters.draw(window)
        asteroids.draw(window)
        bullets.draw(window)
        
        #reload
        if rel_time == True:
            now_time = timer() #read time
       
            if now_time - last_time < 3: #before 3 seconds are over, display reload message
                reload = font2.render('Wait, reload...', 1, (150, 0, 0))
                window.blit(reload, (260, 460))
            else:
                num_fire = 0   #set the bullets counter to zero
                rel_time = False #reset the reload flag
        
        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score = score + 1
            monster = enemy(img_enemy, randint(80, win_height - 80), -40, 80, 50, randint(1,5))
            monsters.add(monster)
            
        if sprite.spritecollide(ship, monsters, False) or lost >=max_lost:
            finish = True
            window.blit(lose, (200, 200))    
        
        if sprite.spritecollide(ship, asteroids, False) or lost >=max_lost:
                finish = True
                window.blit(lose, (200, 200))    
        
        if score >= goal:
           finish = True
           window.blit(win, (200, 200))
        text = font2.render("Score: " + str(score), 1, (255, 255, 255))
        window.blit(text, (10, 20))
 
        text_lose = font2.render("Missed: " + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))
        display.update()
    else:
        finish = False
        score = 0
        lost = 0
        for b in bullets:
            b.kill()
        for m in monsters:
            m.kill()
        time.delay(3000)
        for i in range(1, 6):
            monster = enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)
        
        display.update()
    #the loop is executed each 0.05 sec
    time.delay(50)