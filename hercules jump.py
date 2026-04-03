import pygame, random
pygame.init()

# ---------------- SETTINGS ----------------
WIDTH, HEIGHT = 800, 400
FPS = 60
GRAVITY = 0.8
JUMP_POWER = 15
OBSTACLE_SPEED = 6
COIN_SPEED = 6
OBSTACLE_INTERVAL = 1500  # milliseconds
COIN_INTERVAL = 2000

# Colors
BG_COLOR = (135, 206, 250)
GROUND_COLOR = (34, 139, 34)
HERCULES_COLOR = (255, 215, 0)
OBSTACLE_COLOR = (178, 34, 34)
COIN_COLOR = (255, 223, 0)

# ---------------- INIT ----------------
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hercules Jump")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

# ---------------- PLAYER CLASS ----------------
class Hercules:
    def __init__(self):
        self.x = 100
        self.y = HEIGHT - 60
        self.width = 40
        self.height = 60
        self.vel_y = 0
        self.on_ground = True

    def jump(self):
        if self.on_ground:
            self.vel_y = -JUMP_POWER
            self.on_ground = False

    def update(self):
        self.vel_y += GRAVITY
        self.y += self.vel_y
        if self.y >= HEIGHT - self.height - 20:
            self.y = HEIGHT - self.height - 20
            self.vel_y = 0
            self.on_ground = True

    def draw(self, screen):
        pygame.draw.rect(screen, HERCULES_COLOR, (self.x, self.y, self.width, self.height))

# ---------------- OBSTACLE CLASS ----------------
class Obstacle:
    def __init__(self):
        self.width = 30
        self.height = random.randint(40, 80)
        self.x = WIDTH
        self.y = HEIGHT - self.height - 20

    def update(self):
        self.x -= OBSTACLE_SPEED

    def draw(self, screen):
        pygame.draw.rect(screen, OBSTACLE_COLOR, (self.x, self.y, self.width, self.height))

# ---------------- COIN CLASS ----------------
class Coin:
    def __init__(self):
        self.radius = 10
        self.x = WIDTH
        self.y = random.randint(50, HEIGHT - 100)

    def update(self):
        self.x -= COIN_SPEED

    def draw(self, screen):
        pygame.draw.circle(screen, COIN_COLOR, (int(self.x), int(self.y)), self.radius)

# ---------------- INIT ----------------
player = Hercules()
obstacles = []
coins = []
score = 0
last_obstacle = pygame.time.get_ticks()
last_coin = pygame.time.get_ticks()
running = True

# ---------------- GAME LOOP ----------------
while running:
    clock.tick(FPS)
    screen.fill(BG_COLOR)
    pygame.draw.rect(screen, GROUND_COLOR, (0, HEIGHT-20, WIDTH, 20))

    # INPUT
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.jump()

    # SPAWN OBSTACLES
    now = pygame.time.get_ticks()
    if now - last_obstacle > OBSTACLE_INTERVAL:
        obstacles.append(Obstacle())
        last_obstacle = now
    if now - last_coin > COIN_INTERVAL:
        coins.append(Coin())
        last_coin = now

    # UPDATE PLAYER
    player.update()
    player.draw(screen)

    # UPDATE OBSTACLES
    for obs in obstacles[:]:
        obs.update()
        obs.draw(screen)
        # collision
        if player.x + player.width > obs.x and player.x < obs.x + obs.width and player.y + player.height > obs.y:
            running = False
        # remove off-screen
        if obs.x + obs.width < 0:
            obstacles.remove(obs)

    # UPDATE COINS
    for coin in coins[:]:
        coin.update()
        coin.draw(screen)
        # collect coin
        if (player.x < coin.x < player.x + player.width and
            player.y < coin.y < player.y + player.height):
            score += 1
            coins.remove(coin)
        # remove off-screen
        if coin.x + coin.radius < 0:
            coins.remove(coin)

    # DRAW SCORE
    screen.blit(font.render(f"Score: {score}", True, (0,0,0)), (10,10))

    pygame.display.flip()

pygame.quit()
