import pygame
import random

pygame.init()
pygame.mixer.init()

WIDTH = 800
HEIGHT = 600
FPS = 60

WHITE = (255, 255, 255)
PINK = (247, 135, 147)
YELLOW = (255, 220, 50)

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((50, 30))
        self.image.fill(WHITE)

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.speed = 5
        self.cooldown = 0

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed

        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed

        if self.cooldown > 0:
            self.cooldown -= 1

    def can_shoot(self):
        return self.cooldown == 0

    def reset_cooldown(self):
        self.cooldown = 20

    def get_centre_x(self):
        return self.rect.centerx

    def get_top(self):
        return self.rect.top


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((6, 12))
        self.image.fill(YELLOW)

        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y

        self.speed = 8

    def update(self):
        self.rect.y -= self.speed

        if self.rect.bottom < 0:
            self.kill()


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((40, 30))
        self.image.fill(RED)

        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = random.randint(40, 180)

        self.speed = random.choice([-2, 2])

    def update(self):
        self.rect.x += self.speed

        if self.rect.left <= 0 or self.rect.right >= WIDTH:
            self.speed *= -1


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Lesson 7 Starter")

        self.clock = pygame.time.Clock()
        self.running = True

        self.all_sprites = pygame.sprite.Group()
        self.player_bullets = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()

        self.player = Player(WIDTH // 2, HEIGHT - 60)
        self.all_sprites.add(self.player)

        self.score = 0
        self.font = pygame.font.Font(None, 36)

        self.shoot_sound = pygame.mixer.Sound("shoot.wav")
        pygame.mixer.music.load("music.wav")
        pygame.mixer.music.set_volume(0.4)
        pygame.mixer.music.play(-1)

        for i in range(5):
            self.create_enemy()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and self.player.can_shoot():
                    self.fire_bullet()

    def fire_bullet(self):
        bullet = Bullet(self.player.get_centre_x(), self.player.get_top())

        self.player_bullets.add(bullet)
        self.all_sprites.add(bullet)

        self.player.reset_cooldown()
        self.shoot_sound.play()

    def create_enemy(self):
        enemy = Enemy()

        self.enemies.add(enemy)
        self.all_sprites.add(enemy)


    def update(self):
        self.all_sprites.update()
        self.check_collisions()

        if len(self.enemies) == 0:
            for i in range(5):
                self.create_enemy()


    def check_collisions(self):
        hits = pygame.sprite.groupcollide(self.player_bullets, self.enemies, True, True)

        for hit in hits:
            self.score += 1


    def draw(self):
        self.screen.fill(BLACK)

        self.all_sprites.draw(self.screen)

        score_text = self.font.render("Score: " + str(self.score), True, WHITE)
        self.screen.blit(score_text, (20, 20))

        pygame.display.flip()


game = Game()
game.run()

#add bubbles sound for player (replace shooting sound).


