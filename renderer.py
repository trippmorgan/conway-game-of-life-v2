"""
Renderer class for Conway's Game of Life
Handles all pygame drawing operations
"""
import pygame
from typing import Tuple


# Color constants
DEAD_COLOR = (15, 15, 20)
GRID_LINE_COLOR = (30, 30, 40)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


class Renderer:
    """Handles all pygame drawing for the Game of Life"""
    
    def __init__(self, screen: pygame.Surface, cell_size: int, font: pygame.font.Font) -> None:
        """
        Initialize renderer with pygame objects
        
        Args:
            screen: pygame Surface to draw on
            cell_size: Size of each cell in pixels
            font: pygame Font for UI text
        """
        self.screen = screen
        self.cell_size = cell_size
        self.font = font
    
    @staticmethod
    def get_color(age: int) -> Tuple[int, int, int]:
        """
        Calculate RGB color based on cell age
        
        Args:
            age: Age of the cell
        
        Returns:
            RGB tuple (r, g, b) with values 0-255
        """
        r = min(255, 50 + age * 8)
        g = max(50, 200 - age * 5)
        b = min(255, 255 - (age % 20))
        return (r, g, b)
    
    def draw_grid(self, grid) -> None:
        """
        Draw all cells with age-based coloring
        Uses duck typing - grid must have: cols, rows, get_cell(col, row), get_age(col, row)
        
        Args:
            grid: Grid-like object with required interface
        """
        # Fill background
        self.screen.fill(DEAD_COLOR)
        
        # Get dimensions - use _cols/_rows since Grid class doesn't expose cols/rows yet
        cols = getattr(grid, 'cols', getattr(grid, '_cols', 0))
        rows = getattr(grid, 'rows', getattr(grid, '_rows', 0))
        
        # Draw each cell
        for col in range(cols):
            for row in range(rows):
                if grid.get_cell(col, row) == 1:
                    age = grid.get_age(col, row)
                    color = self.get_color(age)
                    
                    x = col * self.cell_size
                    y = row * self.cell_size
                    
                    pygame.draw.rect(
                        self.screen,
                        color,
                        (x, y, self.cell_size, self.cell_size)
                    )
        
        # Draw grid lines
        for col in range(cols + 1):
            x = col * self.cell_size
            pygame.draw.line(
                self.screen,
                GRID_LINE_COLOR,
                (x, 0),
                (x, rows * self.cell_size)
            )
        
        for row in range(rows + 1):
            y = row * self.cell_size
            pygame.draw.line(
                self.screen,
                GRID_LINE_COLOR,
                (0, y),
                (cols * self.cell_size, y)
            )
    
    def draw_ui(self, grid, paused: bool, fps: int) -> None:
        """
        Draw status bar with game information
        Uses duck typing - grid must have: generation, population properties
        
        Args:
            grid: Grid-like object with generation and population properties
            paused: Whether the simulation is paused
            fps: Current frames per second
        """
        # Status text
        status = "PAUSED" if paused else "RUNNING"
        
        # Build status bar text
        text = (
            f"{status} | Gen: {grid.generation} | Pop: {grid.population} | "
            f"Speed: {fps} FPS | SPACE:Pause R:Random C:Clear G:Glider Gun ↑↓:Speed"
        )
        
        # Render text
        text_surface = self.font.render(text, True, WHITE)
        
        # Draw black background bar
        bar_height = 30
        screen_height = self.screen.get_height()
        pygame.draw.rect(
            self.screen,
            BLACK,
            (0, screen_height - bar_height, self.screen.get_width(), bar_height)
        )
        
        # Draw text on bar
        text_rect = text_surface.get_rect()
        text_rect.midleft = (10, screen_height - bar_height // 2)
        self.screen.blit(text_surface, text_rect)
