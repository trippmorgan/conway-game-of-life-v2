"""Tests for pattern definitions and placement."""
import pytest


class MockGrid:
    """Mock grid for testing pattern placement."""
    
    def __init__(self, cols: int, rows: int):
        self.cols = cols
        self.rows = rows
        self.alive_cells = set()
    
    def toggle_cell(self, col: int, row: int):
        """Mark a cell as alive."""
        self.alive_cells.add((col, row))


def test_gosper_glider_gun_has_36_cells():
    """GOSPER_GLIDER_GUN should have exactly 36 coordinate pairs."""
    from patterns import GOSPER_GLIDER_GUN
    
    assert len(GOSPER_GLIDER_GUN) == 36
    # Verify all are tuples of two integers
    for coord in GOSPER_GLIDER_GUN:
        assert isinstance(coord, tuple)
        assert len(coord) == 2
        assert isinstance(coord[0], int)
        assert isinstance(coord[1], int)


def test_place_pattern_basic():
    """place_pattern should set cells alive at offset positions."""
    from patterns import place_pattern
    
    # Simple test pattern
    pattern = [(0, 0), (1, 0), (2, 0)]  # Horizontal line
    grid = MockGrid(10, 10)
    
    place_pattern(grid, pattern, offset_col=3, offset_row=5)
    
    # Check that cells were set at offset positions
    assert (3, 5) in grid.alive_cells
    assert (4, 5) in grid.alive_cells
    assert (5, 5) in grid.alive_cells
    assert len(grid.alive_cells) == 3


def test_place_pattern_wrapping():
    """place_pattern should wrap coordinates at grid boundaries."""
    from patterns import place_pattern
    
    # Pattern near edge
    pattern = [(0, 0), (1, 0), (2, 0)]
    grid = MockGrid(10, 10)
    
    # Place at position that would go off the right edge
    place_pattern(grid, pattern, offset_col=9, offset_row=5)
    
    # Cells should wrap: 9, 10->0, 11->1
    assert (9, 5) in grid.alive_cells
    assert (0, 5) in grid.alive_cells  # Wrapped
    assert (1, 5) in grid.alive_cells  # Wrapped
    assert len(grid.alive_cells) == 3


def test_place_pattern_vertical_wrapping():
    """place_pattern should wrap vertically too."""
    from patterns import place_pattern
    
    # Vertical pattern
    pattern = [(0, 0), (0, 1), (0, 2)]
    grid = MockGrid(10, 10)
    
    # Place at position that would go off the bottom edge
    place_pattern(grid, pattern, offset_col=5, offset_row=9)
    
    # Cells should wrap: 9, 10->0, 11->1
    assert (5, 9) in grid.alive_cells
    assert (5, 0) in grid.alive_cells  # Wrapped
    assert (5, 1) in grid.alive_cells  # Wrapped
    assert len(grid.alive_cells) == 3


def test_place_pattern_with_gosper_glider_gun():
    """place_pattern should work with the full Gosper Glider Gun pattern."""
    from patterns import GOSPER_GLIDER_GUN, place_pattern
    
    grid = MockGrid(100, 100)
    place_pattern(grid, GOSPER_GLIDER_GUN, offset_col=10, offset_row=10)
    
    # Should have 36 cells alive
    assert len(grid.alive_cells) == 36
    
    # Check a few specific cells from the pattern
    # Left block: (0,4) -> (10,14)
    assert (10, 14) in grid.alive_cells
    # Right block: (35,3) -> (45,13)
    assert (45, 13) in grid.alive_cells
