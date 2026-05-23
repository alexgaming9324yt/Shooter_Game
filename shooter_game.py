#Create your own shooter

import pygame
import random
#clases
class gameSprite(pygame.sprite.Sprite):
    def __init__(self, image_file, x, y, speed=5):
        super().__init__()
        self.image = pygame.image.load(image_file)
        self.image = pygame.transform.scale(self.image, (80, 80))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.speed = speed
    def draw(self, surface):
        surface.blit(self.image, self.rect.topleft)

class gamer(gameSprite):
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_d]:
            self.rect.x += self.speed

        if self.rect.right < 0:
            self.rect.left = width
        if self.rect.left > width:
            self.rect.right = 0
 
class Enemy(gameSprite):
    def __init__(self, image_file, x, y, speed=5):
        super().__init__(image_file, x, y, speed)
    
    def update(self):
        self.rect.y += self.speed
class Bullet(gameSprite):
    def __init__(self, x, y):
        super().__init__("bullet.png", x, y, speed=10)
        self.image = pygame.transform.scale(self.image, (20, 40))
    def update(self):
        self.rect.y -= self.speed 
        if self.rect.bottom < 0:
            self.kill()
#font stuff
pygame.font.init()
#counters
hits = 0
misses = 0
lives = 3
font = pygame.font.Font(None, 36)
#WINDWOS AND OTHER THING#
width = 700
height = 500
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Classic Shoot em'up")
clock = pygame.time.Clock()
FPS = 60
#music 
pygame.mixer.init()

pygame.mixer.music.load('space.ogg')

pygame.mixer.music.play()

fire_sound = pygame.mixer.Sound("fire.ogg")

win_sound = pygame.mixer.Sound("win.ogg")

lose_sound = pygame.mixer.Sound("lose.ogg")
#
#background
background = pygame.image.load("galaxy.jpg")
background = pygame.transform.scale(background, (width, height))
#
#more to be added soon
sound_played = False
#smth i dont know
enemies = pygame.sprite.Group()
bullets = pygame.sprite.Group()
#forgbot stuff
gamer = gamer("rocket.png", width // 2 - 40, height - 80, speed=7)
game_over = False
win = False
#game loop
running = True
while running:
    clock.tick(FPS)
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                bullet = Bullet(gamer.rect.centerx - 10, gamer.rect.top)
                bullets.add(bullet)
                fire_sound.play()
    gamer.update()
    if random.randint(1, 60) == 1:
        enemy_speed = 4 + hits * 0.5
        enemy = Enemy("ufo.png", random.randint(0, width - 80), -80, speed=enemy_speed)
        if random.randint(1, 5) == 1:
            enemy.image = pygame.transform.scale(enemy.image, (120, 120))
        else:
            enemy.health = 2

        enemies.add(enemy)
    if game_over:
        window.fill((0, 0, 0))
        if win:
            text = font.render("YOU WIN!",True, (0, 255, 0))
        else:
            text = font.render("YOU LOSE!",True, (255, 0, 0))
        window.blit(text, (width // 2 - 80, height // 2))
        pygame.display.flip()
        continue
    window.blit(background, (0, 0))
    gamer.draw(window)
    for enemy in enemies:
        enemy.draw(window)
    for bullet in bullets:
        bullet.draw(window)
    for enemy in enemies:
        if enemy.rect.y > height:
            enemies.remove(enemy)
            misses += 1
    enemies.update()
    bullets.update()
    
    hits_list = pygame.sprite.groupcollide(enemies, bullets, True, True)
    hits += len(hits_list)
    if hits >= 10:
        game_over = True
        win = True
    if misses > 3:
        game_over = True
        win = False
    collided_enemy = pygame.sprite.spritecollideany(gamer, enemies)
    
    if collided_enemy:
        collided_enemy.kill()
        lives -= 1
        if lives <= 0:
            game_over = True
            win = False

    for bullet in bullets:
        for enemy in enemies:
            if bullet.rect.colliderect(enemy.rect):
                bullet.kill()
                enemy.health -= 1

                if enemy.health <= 0:
                    enemy.kill()
                    hits += 1

    if game_over and not sound_played:
        pygame.mixer.music.fadeout(500)
        if win:
            win_sound.play()
        else:
            lose_sound.play()
        sound_played = True
    text_hits = font.render("Hits: " + str(hits), True, (255, 255 ,255))
    text_misses = font.render("Misses: " + str(misses), True, (255, 255 ,255))
    text_lives = font.render("Lives: " + str(lives), True, (255,255,255))
    window.blit(text_lives, (10,70))
    window.blit(text_hits, (10, 10))
    window.blit(text_misses, (10, 40))
    pygame.display.flip()
