import pygame 
import time 
import random

pygame.init()
clock = pygame.time.Clock()
window = pygame.display.set_mode((720, 480))
pygame.display.set_caption("Shooter Game")
WHITE = (255, 255, 255)
alien_list = []
pygame.font.init()
font = pygame.font.Font(None, 36) 


# Character Class
class Personaje(pygame.sprite.Sprite):
    def __init__(self, x, y, image, speed):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(image), (80, 80))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
    
    def collide(self, rect):
        return self.rect.colliderect(rect)

class Player(Personaje):
    def __init__(self, x, y, image, speed):
        super().__init__(x, y, image, speed)
    def move(self):
        keys = pygame.key.get_pressed()
        movimiento_x = 0
        
        if keys[pygame.K_LEFT] and self.rect.x > 0:
            movimiento_x = -5
        if keys[pygame.K_RIGHT] and self.rect.x < 720 - self.image.get_width():
            movimiento_x = 5
        self.rect.x += movimiento_x

class Enemy(Personaje):
    def __init__(self):
        random_speed = random.randint(2, 4)
        super().__init__(random.randint(0, 640), 0, "alien_image.png", random_speed)
    def catch(self):
        self.rect.y += self.speed

class Boss(Personaje):
    def __init__(self, x=400, y=0, image="alien_boss_img.png", speed=0):
        super().__init__(x, y, image, speed)

class Bullet(pygame.sprite.Sprite):
    def __init__(self, spacex, spacey):
        super().__init__()
        self.x = spacex 
        self.y = spacey 
        self.speed = 4 
        self.color = WHITE 
        self.width = 3
        self.height = 5
        self.image = pygame.Surface((self.width, self.height))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
    def shoot(self):
        self.y -= self.speed
        self.rect.y = self.y

spaceship = Player(400, 400, "spaceship.png", 5)
spaceship.reset()

alien = Enemy()
alien.reset()

boss = Boss()
boss.reset()

bullet_list = []
last_space_pressed = False

def game_status(game_over):
    if game_over == False:
        window.fill(WHITE)
        you_won_image = pygame.transform.scale(pygame.image.load("you_win.png"), (498, 498))
        window.blit(you_won_image, (125, 0))
        pygame.display.update()
    if game_over == True:
        window.fill(WHITE)
        you_lose_image = pygame.transform.scale(pygame.image.load("you_lose.png"), (498, 498))
        window.blit(you_lose_image, (125, 0))
        pygame.display.update()   
        
def new_level(level_count, parameters, final_level, alien_resistance=5):
    last_spawn_time = time.time()
    alien_lost = 0 
    alien_count = 0
    while final_level == False:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
        if alien_lost >= 5:
            game_status(True)
            time.sleep(5)
            break
        if alien_count >= parameters["alien_min"]:
            game_status(False)
            time.sleep(5)
            break
        if final_level == True:
            pass
        random_number = random.randint(40, 680)
        window.fill((0, 0, 0))
        text = font.render(f"Nivel {level_count}", 1, (255, 255, 255))
        window.blit(text, (10, 20))
        text = font.render("Puntaje: " + str(alien_count), 1, (255, 255, 255))
        window.blit(text, (10, 40)) 
        text = font.render("Perdidos: " + str(alien_lost), 1, (255, 255, 255))
        window.blit(text, (10, 60)) 
        #text = font.render("Frame Rate: " + str(int(clock.get_fps())), 1, (255, 255, 255)) # For testing :D
        #window.blit(text, (10, 80))
        spaceship.reset()
        spaceship.move()
        boss.reset()
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and not last_space_pressed:
            new_bullet = Bullet(spaceship.rect.x + 40, spaceship.rect.y)
            bullet_list.append(new_bullet)
        last_space_pressed = keys[pygame.K_SPACE]
        for bullet in bullet_list:
            bullet.shoot()
            window.blit(bullet.image, (bullet.rect.x, bullet.rect.y))
            if bullet.rect.y < 0:
                bullet_list.remove(bullet)
        current_time = time.time()
        if current_time - last_spawn_time >= parameters["spawn_interval"]:
            if len(alien_list) < parameters["max_aliens"]:
                new_alien = Enemy()
                alien_list.append(new_alien)
            else:
                pass
            last_spawn_time = current_time
        for alien in alien_list:
            alien.reset()
            alien.catch()
            if spaceship.collide(alien):
                game_status(True)
                time.sleep(5)
                break
            if alien.rect.y > 480 :
                alien_list.remove(alien)
                alien_lost += 1
            for bullet in bullet_list:
                if alien.collide(bullet.rect):
                    alien_list.remove(alien)
                    bullet_list.remove(bullet)
                    alien_count += 1
        pygame.display.update()
        clock.tick(40) 
parameters_lv1 = {
    "max_aliens": 10,
    "spawn_interval": 1,
    "alien_count": 0,
    "alien_min": 10
}
parameters_lv2 = {
    "max_aliens": 20,
    "spawn_interval": 0.5,
    "alien_count": 0,
    "alien_min": 20
}
parameters_lv3 = {
    "max_aliens": 25,
    "spawn_interval": 0.25,
    "alien_count": 0,
    "alien_min": 25
}
new_level("1", parameters_lv1, False)
new_level("2", parameters_lv2, False)
new_level("Final", parameters_lv3, False) 