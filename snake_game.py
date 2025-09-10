import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Game constants
WIDTH = 640
HEIGHT = 480
BLOCK_SIZE = 20
FPS = 10

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Create game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Clock
clock = pygame.time.Clock()


def draw_snake(snake):
    for segment in snake:
        pygame.draw.rect(
            screen, GREEN, (segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE))


def draw_food(food):
    pygame.draw.rect(screen, RED, (food[0], food[1], BLOCK_SIZE, BLOCK_SIZE))


def show_score(score):
    font = pygame.font.SysFont("Arial", 24)
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, [10, 10])


def spawn_food(snake):
    """Spawn food not overlapping with snake body"""
    while True:
        x = random.randrange(0, WIDTH, BLOCK_SIZE)
        y = random.randrange(0, HEIGHT, BLOCK_SIZE)
        if (x, y) not in snake:
            return (x, y)


def game_over():
    font = pygame.font.SysFont("Arial", 48)
    text = font.render("GAME OVER", True, RED)
    screen.blit(text, [WIDTH // 3, HEIGHT // 3])
    pygame.display.flip()
    pygame.time.delay(2000)
    main()  # restart game


def main():
    snake = [(100, 50), (80, 50), (60, 50)]
    snake_direction = "RIGHT"
    food = spawn_food(snake)
    score = 0

    while True:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and snake_direction != "DOWN":
                    snake_direction = "UP"
                elif event.key == pygame.K_DOWN and snake_direction != "UP":
                    snake_direction = "DOWN"
                elif event.key == pygame.K_LEFT and snake_direction != "RIGHT":
                    snake_direction = "LEFT"
                elif event.key == pygame.K_RIGHT and snake_direction != "LEFT":
                    snake_direction = "RIGHT"

        # Move snake
        head_x, head_y = snake[0]
        if snake_direction == "UP":
            head_y -= BLOCK_SIZE
        elif snake_direction == "DOWN":
            head_y += BLOCK_SIZE
        elif snake_direction == "LEFT":
            head_x -= BLOCK_SIZE
        elif snake_direction == "RIGHT":
            head_x += BLOCK_SIZE

        new_head = (head_x, head_y)

        # Check wall collision
        if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT:
            game_over()

        # Check self collision
        if new_head in snake:
            game_over()

        # Insert new head
        snake.insert(0, new_head)

        # Check food collision
        if new_head == food:
            score += 1
            food = spawn_food(snake)  # generate new food
            # Don't remove tail → snake grows
        else:
            snake.pop()  # move normally

        # Draw everything
        screen.fill(BLACK)
        draw_snake(snake)
        draw_food(food)
        show_score(score)

        pygame.display.flip()
        clock.tick(FPS)


# Run the game
main()
