import pygame
import asyncio
import random

# Constants
WIDTH, HEIGHT = 800, 600
CELL_SIZE = 10
COLS, ROWS = WIDTH // CELL_SIZE, HEIGHT // CELL_SIZE

# Colors
BLACK = (0, 0, 0)
DEAD_COLOR = (15, 15, 20)
GRID_LINE_COLOR = (30, 30, 40)

def get_color(age):
    # Color shifts from neon blue -> purple -> hot pink as cells survive longer
    r = min(255, 50 + age * 8)
    g = max(50, 200 - age * 5)
    b = min(255, 255 - (age % 20))
    return (r, g, b)

def create_grid():
    return [[0 for _ in range(ROWS)] for _ in range(COLS)]

def create_age_grid():
    return [[0 for _ in range(ROWS)] for _ in range(COLS)]

def randomize_grid(grid, age_grid):
    for c in range(COLS):
        for r in range(ROWS):
            state = random.choice([0, 1])
            grid[c][r] = state
            age_grid[c][r] = 1 if state else 0

def get_neighbors(grid, c, r):
    sum_neighbors = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            if i == 0 and j == 0: continue
            x = (c + i) % COLS
            y = (r + j) % ROWS
            sum_neighbors += grid[x][y]
    return sum_neighbors

async def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Conway's Game of Life - Trippy Edition")
    
    font = pygame.font.SysFont(None, 24)
    clock = pygame.time.Clock()

    grid = create_grid()
    age_grid = create_age_grid()
    randomize_grid(grid, age_grid)

    running = True
    paused = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    randomize_grid(grid, age_grid)
                elif event.key == pygame.K_c:
                    grid = create_grid()
                    age_grid = create_age_grid()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                c, r = x // CELL_SIZE, y // CELL_SIZE
                if 0 <= c < COLS and 0 <= r < ROWS:
                    grid[c][r] = 1 if grid[c][r] == 0 else 0
                    age_grid[c][r] = 1 if grid[c][r] == 1 else 0

        screen.fill(BLACK)

        # Draw grid
        for c in range(COLS):
            for r in range(ROWS):
                rect = (c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                if grid[c][r] == 1:
                    pygame.draw.rect(screen, get_color(age_grid[c][r]), rect)
                    pygame.draw.rect(screen, GRID_LINE_COLOR, rect, 1)
                else:
                    pygame.draw.rect(screen, DEAD_COLOR, rect)
                    pygame.draw.rect(screen, GRID_LINE_COLOR, rect, 1)

        # Draw UI
        status = "PAUSED" if paused else "RUNNING"
        text = font.render(f"{status} | SPACE: Pause/Play | R: Random | C: Clear | Click: Toggle Cell", True, (200, 200, 200))
        screen.blit(text, (10, HEIGHT - 30))

        if not paused:
            new_grid = create_grid()
            new_age_grid = create_age_grid()
            for c in range(COLS):
                for r in range(ROWS):
                    state = grid[c][r]
                    neighbors = get_neighbors(grid, c, r)

                    if state == 0 and neighbors == 3:
                        new_grid[c][r] = 1
                        new_age_grid[c][r] = 1
                    elif state == 1 and (neighbors < 2 or neighbors > 3):
                        new_grid[c][r] = 0
                        new_age_grid[c][r] = 0
                    else:
                        new_grid[c][r] = state
                        if state == 1:
                            new_age_grid[c][r] = age_grid[c][r] + 1
                        else:
                            new_age_grid[c][r] = 0
            grid = new_grid
            age_grid = new_age_grid

        pygame.display.flip()
        
        # Asyncio sleep is REQUIRED for Pygbag web compilation to yield to browser loop
        await asyncio.sleep(0)
        clock.tick(15)  # 15 FPS

    pygame.quit()

if __name__ == "__main__":
    asyncio.run(main())
