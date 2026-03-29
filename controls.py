"""Input handling for Conway's Game of Life."""
from typing import Dict, List, Optional, Tuple, Any
import pygame


# FPS options for speed cycling
FPS_OPTIONS: List[int] = [5, 10, 15, 30, 60]


def get_fps_from_index(index: int) -> int:
    """
    Get FPS value from index in FPS_OPTIONS list.
    
    Args:
        index: Index into FPS_OPTIONS (0-4)
    
    Returns:
        FPS value at that index
    """
    return FPS_OPTIONS[index]


def clamp_fps_index(index: int, delta: int) -> int:
    """
    Add delta to index and clamp to valid FPS_OPTIONS range.
    
    Args:
        index: Current index (0-4)
        delta: Amount to add (+1, -1, or 0 typically)
    
    Returns:
        New index clamped to [0, len(FPS_OPTIONS)-1]
    """
    new_index = index + delta
    return max(0, min(new_index, len(FPS_OPTIONS) - 1))


def handle_events(events: List[Any], cell_size: int) -> Dict[str, Any]:
    """
    Process pygame events and return dict of actions.
    
    Args:
        events: List of pygame events from pygame.event.get()
        cell_size: Size of each cell in pixels for coordinate conversion
    
    Returns:
        Dict with keys:
            - quit: bool - True if QUIT event received
            - toggle_pause: bool - True if Space pressed
            - randomize: bool - True if R pressed
            - clear: bool - True if C pressed
            - place_glider_gun: Optional[Tuple[int, int]] - Grid coords if G pressed
            - toggle_cell: Optional[Tuple[int, int]] - Grid coords if mouse clicked
            - speed_change: int - +1 for up arrow, -1 for down arrow, 0 otherwise
    """
    # Initialize result dict with default values
    result: Dict[str, Any] = {
        "quit": False,
        "toggle_pause": False,
        "randomize": False,
        "clear": False,
        "place_glider_gun": None,
        "toggle_cell": None,
        "speed_change": 0
    }
    
    # Process all events
    for event in events:
        if event.type == pygame.QUIT:
            result["quit"] = True
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                result["toggle_pause"] = True
            elif event.key == pygame.K_r:
                result["randomize"] = True
            elif event.key == pygame.K_c:
                result["clear"] = True
            elif event.key == pygame.K_g:
                # Get mouse position and convert to grid coordinates
                mouse_x, mouse_y = pygame.mouse.get_pos()
                grid_col = mouse_x // cell_size
                grid_row = mouse_y // cell_size
                result["place_glider_gun"] = (grid_col, grid_row)
            elif event.key == pygame.K_UP:
                result["speed_change"] = 1
            elif event.key == pygame.K_DOWN:
                result["speed_change"] = -1
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                # Convert pixel position to grid coordinates
                grid_col = event.pos[0] // cell_size
                grid_row = event.pos[1] // cell_size
                result["toggle_cell"] = (grid_col, grid_row)
    
    return result
