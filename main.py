"""Conway's Game of Life - Main entry point"""
import pygame
import asyncio
from grid import Grid
from renderer import Renderer
from controls import handle_events, get_fps_from_index, clamp_fps_index
from patterns import place_pattern, GOSPER_GLIDER_GUN


async def main():
    # Init pygame
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Conway's Game of Life v2")
    font = pygame.font.SysFont(None, 24)
    clock = pygame.time.Clock()
    
    # Create game objects
    grid = Grid(80, 60)
    renderer = Renderer(screen, 10, font)
    grid.randomize()
    
    # Game state
    running = True
    paused = False
    fps_index = 2  # Start at 15 FPS
    
    while running:
        # Handle events
        events = pygame.event.get()
        actions = handle_events(events, 10)
        
        # Apply actions
        if actions["quit"]:
            running = False
        if actions["toggle_pause"]:
            paused = not paused
        if actions["randomize"]:
            grid.randomize()
        if actions["clear"]:
            grid.clear()
        if actions["place_glider_gun"]:
            col, row = actions["place_glider_gun"]
            place_pattern(grid, GOSPER_GLIDER_GUN, col, row)
        if actions["toggle_cell"]:
            col, row = actions["toggle_cell"]
            if 0 <= col < grid.cols and 0 <= row < grid.rows:
                grid.toggle_cell(col, row)
        if actions["speed_change"]:
            fps_index = clamp_fps_index(fps_index, actions["speed_change"])
        
        # Tick simulation
        if not paused:
            grid.tick()
        
        # Draw
        renderer.draw_grid(grid)
        renderer.draw_ui(grid, paused, get_fps_from_index(fps_index))
        pygame.display.flip()
        
        # Pygbag compatibility
        await asyncio.sleep(0)
        clock.tick(get_fps_from_index(fps_index))
    
    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())
