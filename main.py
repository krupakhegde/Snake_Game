"""Snake game built with Python and pygame."""
import pygame
import random

# --- Settings ---------------------------------------------------------
WIDTH, HEIGHT = 600, 400
BLOCK = 20 #size of grid
SPEED = 6   # game updates per second; lower = slower

BG_COLOR = (20, 20, 20)
SNAKE_COLOR = (0, 200, 0)
FOOD_COLOR = (220, 50, 50)
TEXT_COLOR = (255, 255, 255)
HINT_COLOR = (200, 200, 200)

KEY_TO_DIRECTION = {
    pygame.K_UP: (0, -BLOCK),
    pygame.K_DOWN: (0, BLOCK),
    pygame.K_LEFT: (-BLOCK, 0),
    pygame.K_RIGHT: (BLOCK, 0),
}

# Game Logic ----------
def new_food(snake):
    """Pick a random grid position that is not on the snake."""
    while True:
        pos = (random.randrange(0, WIDTH, BLOCK),
               random.randrange(0, HEIGHT, BLOCK))
        if pos not in snake:
            return pos

def reset_game():
    """Return a fresh snake, direction and food for a new game."""
    snake = [(300, 200), (280, 200), (260, 200)]
    direction = (BLOCK, 0)
    return snake, direction, new_food(snake)

def turn(direction, key):
    """Return the new direction for a key press, blocking 180-degree turns."""
    new_direction = KEY_TO_DIRECTION.get(key)
    if new_direction is None:
        return direction
    if new_direction == (-direction[0], -direction[1]):
        return direction
    return new_direction

def update(snake, direction, food, score):
    """Move the snake one step. Return (snake, food, score, game_over)."""
    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

    hit_wall = head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT
    if hit_wall or head in snake:
        return snake, food, score, True

    snake.insert(0, head)
    if head == food:
        score += 1
        food = new_food(snake)
    else:
        snake.pop()
    return snake, food, score, False

#Drawing---------------------
def draw(screen, font, big_font, snake, food, score, game_over):
    screen.fill(BG_COLOR)
    pygame.draw.rect(screen, FOOD_COLOR, (food[0], food[1], BLOCK, BLOCK))
    for x, y in snake:
        pygame.draw.rect(screen, SNAKE_COLOR, (x, y, BLOCK, BLOCK))

    screen.blit(font.render(f"Score: {score}", True, TEXT_COLOR), (10, 10))

    if game_over:
        over = big_font.render("Game Over", True, TEXT_COLOR)
        hint = font.render("Press Space to restart", True, HINT_COLOR)
        screen.blit(over, over.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
        screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))

    pygame.display.flip()

#Main Programme-------------
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 24)
    big_font = pygame.font.SysFont("arial", 48)

    snake, direction, food = reset_game()
    score = 0
    game_over = False

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if game_over and event.key == pygame.K_SPACE:
                    snake, direction, food = reset_game()
                    score = 0
                    game_over = False
                elif not game_over:
                    direction = turn(direction, event.key)

        if not game_over:
            snake, food, score, game_over = update(snake, direction, food, score)

        draw(screen, font, big_font, snake, food, score, game_over)
        clock.tick(SPEED)

    pygame.quit()


if __name__ == "__main__":
    main()