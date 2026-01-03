import pygame
import random

# Initialize pygame
pygame.init()
SIZE = (400, 600)
screen = pygame.display.set_mode(SIZE)
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
running = True

# Game constants
GAP = 150  # Gap between top and bottom pipes
PIPE_SPAWN_TIME = 1500  # Milliseconds between pipe spawns
PIPE_WIDTH = 60  # Display width for pipes
TIP_HEIGHT = 24  # Display height for pipe tip (scaled from 120px original)

# Load images
background = pygame.image.load("images/background.jpg")
background = pygame.transform.scale(background, SIZE)

# Load pipe images (body and tip separately for proper stretching)
pipe_body_img = pygame.image.load("images/pipe_body.png")
pipe_tip_img = pygame.image.load("images/pipe_tip.png")

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # Load all animation frames
        self.frames = []
        for i in range(10):
            frame = pygame.image.load(f"images/bird_frames/bird_{i}.png")
            frame = pygame.transform.scale(frame, (40, 30))
            self.frames.append(frame)
        self.frame_index = 0
        self.animation_speed = 0.2  # Frames per game tick
        self.image = self.frames[0]
        self.rect = self.image.get_rect(center=(80, SIZE[1] // 2))
        self.velocity = 0
        self.gravity = 0.5
        self.flap_power = -8

    def update(self):
        # Animate the bird (cycle through frames)
        self.frame_index += self.animation_speed
        if self.frame_index >= len(self.frames):
            self.frame_index = 0
        self.image = self.frames[int(self.frame_index)]

        # TODO 1: Apply gravity and update bird position
        # Hint: Add gravity to velocity, then add velocity to rect.y
        pass

    def flap(self):
        self.velocity = self.flap_power

class Pipe(pygame.sprite.Sprite):
    def __init__(self, x, gap_y, height, is_top=False):
        super().__init__()
        self.is_top = is_top
        self.speed = 3
        self.passed = False

        # Scale tip to display size (keep proportions)
        tip = pygame.transform.scale(pipe_tip_img, (PIPE_WIDTH, TIP_HEIGHT))

        # Calculate body height (total height minus tip)
        body_height = height - TIP_HEIGHT

        # Scale body to needed height
        body = pygame.transform.scale(pipe_body_img, (PIPE_WIDTH, body_height))

        # Create the final pipe surface
        self.image = pygame.Surface((PIPE_WIDTH, height), pygame.SRCALPHA)

        if is_top:
            # Top pipe: body at top, tip at bottom (rim faces down toward gap)
            # Original tip has rim at top, so flip it for top pipe
            tip_flipped = pygame.transform.flip(tip, False, True)
            self.image.blit(body, (0, 0))
            self.image.blit(tip_flipped, (0, body_height))
            self.rect = self.image.get_rect(bottomleft=(x, gap_y))
        else:
            # Bottom pipe: tip at top (rim faces up toward gap), body below
            # Original tip has rim at top, so no flip needed
            self.image.blit(tip, (0, 0))
            self.image.blit(body, (0, TIP_HEIGHT))
            self.rect = self.image.get_rect(topleft=(x, gap_y + GAP))

    def update(self):
        # TODO 3: Move pipe to the left
        # Hint: Subtract speed from rect.x
        pass

def spawn_pipes():
    # Generate random gap position
    gap_y = random.randint(100, SIZE[1] - 100 - GAP)

    # Calculate pipe heights
    top_height = gap_y
    bottom_height = SIZE[1] - (gap_y + GAP)

    # Ensure minimum height for pipes
    min_height = TIP_HEIGHT + 20
    if top_height < min_height:
        top_height = min_height
        gap_y = top_height
    if bottom_height < min_height:
        bottom_height = min_height

    # Create pipes
    top_pipe = Pipe(SIZE[0], gap_y, top_height, is_top=True)
    bottom_pipe = Pipe(SIZE[0], gap_y, bottom_height, is_top=False)
    return top_pipe, bottom_pipe

def game_over_screen():
    global running
    screen.fill("black")
    font = pygame.font.Font(None, 50)
    game_over_text = font.render("Game Over", True, "white")
    score_display = font.render(f"Score: {score}", True, "white")
    text_rect = game_over_text.get_rect(center=(SIZE[0] // 2, SIZE[1] // 2 - 30))
    score_rect = score_display.get_rect(center=(SIZE[0] // 2, SIZE[1] // 2 + 30))
    screen.blit(game_over_text, text_rect)
    screen.blit(score_display, score_rect)
    pygame.display.update()
    pygame.time.wait(3000)
    running = False

# Initialize game objects
bird = Bird()
bird_group = pygame.sprite.GroupSingle(bird)
pipe_group = pygame.sprite.Group()

# Game variables
score = 0
font = pygame.font.Font(None, 50)
game_started = False  # Game waits for first spacebar press

# Timer for spawning pipes (don't start until game begins)
SPAWN_PIPE = pygame.USEREVENT

# Main game loop
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # TODO 2: Make the bird flap when spacebar is pressed
        # Hint: Check if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE
        # If game hasn't started yet, set game_started to True and start the pipe timer
        # with pygame.time.set_timer(SPAWN_PIPE, PIPE_SPAWN_TIME)
        # Then call bird.flap()
        pass

        # TODO 4: Spawn pipes when timer event occurs
        # Hint: Check if the event type is SPAWN_PIPE and game has started
        # Call spawn_pipes() and add both returned pipes to pipe_group
        pass

    if game_started:
        # Update sprites
        bird_group.update()
        pipe_group.update()

        # Remove pipes that are off screen
        for pipe in pipe_group:
            if pipe.rect.right < 0:
                pipe.kill()

        # TODO 5: Collision detection
        # Hint: Use pygame.sprite.spritecollide(bird, pipe_group, False) for pipe collision
        # Check if bird.rect.bottom >= SIZE[1] (ground) or bird.rect.top <= 0 (ceiling)
        # If any collision, call game_over_screen()
        pass

        # TODO 6: Update score when bird passes a pipe
        # Hint: Loop through pipes and check if bird has passed each one
        # Mark passed pipes and add to score (only count once per pipe pair)
        pass

    # Drawing
    screen.blit(background, (0, 0))
    pipe_group.draw(screen)
    bird_group.draw(screen)

    # Draw score
    score_text = font.render(f"Score: {score}", True, "white")
    screen.blit(score_text, (10, 10))

    # Draw "Press SPACE to start" message if game hasn't started
    if not game_started:
        start_font = pygame.font.Font(None, 36)
        start_text = start_font.render("Press SPACE to start", True, "white")
        start_rect = start_text.get_rect(center=(SIZE[0] // 2, SIZE[1] // 2 + 50))
        screen.blit(start_text, start_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
