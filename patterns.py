"""Pattern definitions for Conway's Game of Life."""
from typing import List, Tuple, Protocol


class GridProtocol(Protocol):
    """Protocol for grid-like objects that support pattern placement."""
    cols: int
    rows: int
    
    def toggle_cell(self, col: int, row: int) -> None:
        """Toggle a cell at the given coordinates."""
        ...


# Gosper Glider Gun pattern (36 cells)
# Standard coordinates as offset tuples (col, row)
GOSPER_GLIDER_GUN: List[Tuple[int, int]] = [
    # Left block
    (0, 4), (0, 5), (1, 4), (1, 5),
    # Left ship
    (10, 4), (10, 5), (10, 6), (11, 3), (11, 7), (12, 2), (12, 8), (13, 2), (13, 8),
    # Middle
    (14, 5), (15, 3), (15, 7), (16, 4), (16, 5), (16, 6), (17, 5),
    # Right ship
    (20, 2), (20, 3), (20, 4), (21, 2), (21, 3), (21, 4), (22, 1), (22, 5),
    # Right extension
    (24, 0), (24, 1), (24, 5), (24, 6),
    # Right block
    (34, 2), (34, 3), (35, 2), (35, 3)
]


def place_pattern(
    grid: GridProtocol,
    pattern: List[Tuple[int, int]],
    offset_col: int,
    offset_row: int
) -> None:
    """
    Place a pattern on the grid at the specified offset.
    
    Args:
        grid: Grid object with cols, rows attributes and toggle_cell method
        pattern: List of (col, row) coordinate tuples defining the pattern
        offset_col: Column offset for pattern placement
        offset_row: Row offset for pattern placement
    
    The function uses modulo arithmetic to wrap coordinates at grid boundaries.
    """
    for pcol, prow in pattern:
        # Calculate absolute position with wrapping
        col = (offset_col + pcol) % grid.cols
        row = (offset_row + prow) % grid.rows
        grid.toggle_cell(col, row)
