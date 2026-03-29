"""
Test suite for Grid class - Conway's Game of Life
TDD: Tests written FIRST before implementation
"""
import pytest
from grid import Grid


class TestGridInitialization:
    """Test grid creation and basic state"""
    
    def test_grid_creates_with_correct_dimensions(self):
        grid = Grid(10, 8)
        assert grid is not None
        # Verify we can access cells
        for c in range(10):
            for r in range(8):
                assert grid.get_cell(c, r) == 0
    
    def test_grid_starts_empty(self):
        grid = Grid(5, 5)
        assert grid.population == 0
        assert grid.generation == 0


class TestCellManipulation:
    """Test individual cell operations"""
    
    def test_toggle_cell_activates_dead_cell(self):
        grid = Grid(5, 5)
        grid.toggle_cell(2, 2)
        assert grid.get_cell(2, 2) == 1
        assert grid.population == 1
    
    def test_toggle_cell_deactivates_live_cell(self):
        grid = Grid(5, 5)
        grid.toggle_cell(2, 2)
        grid.toggle_cell(2, 2)
        assert grid.get_cell(2, 2) == 0
        assert grid.population == 0
    
    def test_clear_removes_all_cells(self):
        grid = Grid(5, 5)
        grid.toggle_cell(0, 0)
        grid.toggle_cell(1, 1)
        grid.toggle_cell(2, 2)
        grid.clear()
        assert grid.population == 0
        assert grid.get_cell(0, 0) == 0
        assert grid.get_cell(1, 1) == 0
        assert grid.get_cell(2, 2) == 0
    
    def test_randomize_populates_grid(self):
        grid = Grid(10, 10)
        grid.randomize()
        # With 100 cells, extremely unlikely to be all dead or all alive
        assert 0 < grid.population < 100


class TestNeighborCounting:
    """Test neighbor counting with edge wrapping"""
    
    def test_get_neighbors_counts_correctly(self):
        grid = Grid(5, 5)
        # Create a plus pattern centered at (2, 2)
        grid.toggle_cell(2, 1)  # top
        grid.toggle_cell(2, 3)  # bottom
        grid.toggle_cell(1, 2)  # left
        grid.toggle_cell(3, 2)  # right
        
        assert grid.get_neighbors(2, 2) == 4
        assert grid.get_neighbors(2, 1) == 2  # has left and right neighbors
    
    def test_get_neighbors_wraps_at_edges(self):
        grid = Grid(5, 5)
        # Place cells at corners and edges to test wrapping
        grid.toggle_cell(0, 0)    # top-left corner
        grid.toggle_cell(4, 4)    # bottom-right corner
        grid.toggle_cell(4, 0)    # top-right corner
        
        # Top-left should see bottom-right as neighbor (wrapping)
        neighbors = grid.get_neighbors(0, 0)
        assert neighbors == 2  # wraps to bottom-right and top-right


class TestConwayRules:
    """Test Conway's Game of Life rules (B3/S23)"""
    
    def test_birth_rule_exactly_3_neighbors(self):
        """Dead cell with exactly 3 neighbors becomes alive"""
        grid = Grid(5, 5)
        # Create 3 neighbors around (2, 2)
        grid.toggle_cell(1, 1)
        grid.toggle_cell(2, 1)
        grid.toggle_cell(3, 1)
        
        assert grid.get_cell(2, 2) == 0
        grid.tick()
        assert grid.get_cell(2, 2) == 1  # Birth!
        assert grid.get_age(2, 2) == 1
    
    def test_death_by_underpopulation(self):
        """Live cell with <2 neighbors dies"""
        grid = Grid(5, 5)
        grid.toggle_cell(2, 2)  # alive cell
        grid.toggle_cell(2, 1)  # 1 neighbor
        
        assert grid.get_cell(2, 2) == 1
        grid.tick()
        assert grid.get_cell(2, 2) == 0  # Dies from loneliness
    
    def test_death_by_overpopulation(self):
        """Live cell with >3 neighbors dies"""
        grid = Grid(5, 5)
        # Center cell surrounded by 4 neighbors
        grid.toggle_cell(2, 2)
        grid.toggle_cell(1, 1)
        grid.toggle_cell(2, 1)
        grid.toggle_cell(3, 1)
        grid.toggle_cell(1, 2)
        
        assert grid.get_cell(2, 2) == 1
        grid.tick()
        assert grid.get_cell(2, 2) == 0  # Dies from overcrowding
    
    def test_survival_with_2_neighbors(self):
        """Live cell with 2 neighbors survives"""
        grid = Grid(5, 5)
        grid.toggle_cell(2, 2)
        grid.toggle_cell(2, 1)
        grid.toggle_cell(2, 3)
        
        grid.tick()
        assert grid.get_cell(2, 2) == 1  # Survives
        assert grid.get_age(2, 2) == 2  # Age incremented
    
    def test_survival_with_3_neighbors(self):
        """Live cell with 3 neighbors survives"""
        grid = Grid(5, 5)
        grid.toggle_cell(2, 2)
        grid.toggle_cell(1, 1)
        grid.toggle_cell(2, 1)
        grid.toggle_cell(3, 1)
        
        grid.tick()
        assert grid.get_cell(2, 2) == 1  # Survives
        assert grid.get_age(2, 2) == 2


class TestCellAging:
    """Test cell age tracking"""
    
    def test_newborn_cell_has_age_1(self):
        grid = Grid(5, 5)
        # Create birth conditions
        grid.toggle_cell(1, 1)
        grid.toggle_cell(2, 1)
        grid.toggle_cell(3, 1)
        
        grid.tick()
        assert grid.get_age(2, 2) == 1
    
    def test_surviving_cell_ages(self):
        grid = Grid(5, 5)
        # Stable block pattern
        grid.toggle_cell(2, 2)
        grid.toggle_cell(2, 3)
        grid.toggle_cell(3, 2)
        grid.toggle_cell(3, 3)
        
        initial_age = grid.get_age(2, 2)
        grid.tick()
        assert grid.get_age(2, 2) == initial_age + 1
        grid.tick()
        assert grid.get_age(2, 2) == initial_age + 2
    
    def test_dead_cell_has_age_0(self):
        grid = Grid(5, 5)
        grid.toggle_cell(2, 2)
        # Cell will die (no neighbors)
        grid.tick()
        assert grid.get_age(2, 2) == 0


class TestGridStates:
    """Test special grid states"""
    
    def test_empty_grid_stays_empty(self):
        grid = Grid(10, 10)
        grid.tick()
        assert grid.population == 0
    
    def test_full_grid_dies_completely(self):
        """All cells die from overpopulation (8 neighbors each)"""
        grid = Grid(3, 3)
        # Fill entire grid
        for c in range(3):
            for r in range(3):
                grid.toggle_cell(c, r)
        
        assert grid.population == 9
        grid.tick()
        # All cells should die (each has 8 neighbors)
        assert grid.population == 0


class TestGenerationTracking:
    """Test generation counter"""
    
    def test_generation_starts_at_zero(self):
        grid = Grid(5, 5)
        assert grid.generation == 0
    
    def test_generation_increments_on_tick(self):
        grid = Grid(5, 5)
        grid.toggle_cell(2, 2)
        
        grid.tick()
        assert grid.generation == 1
        
        grid.tick()
        assert grid.generation == 2
        
        grid.tick()
        assert grid.generation == 3
    
    def test_clear_does_not_reset_generation(self):
        """Generation counter persists through clear (design choice)"""
        grid = Grid(5, 5)
        grid.toggle_cell(2, 2)
        grid.tick()
        grid.tick()
        
        generation_before = grid.generation
        grid.clear()
        assert grid.generation == generation_before


class TestPopulationCounting:
    """Test population tracking"""
    
    def test_population_counts_live_cells(self):
        grid = Grid(5, 5)
        assert grid.population == 0
        
        grid.toggle_cell(0, 0)
        assert grid.population == 1
        
        grid.toggle_cell(1, 1)
        assert grid.population == 2
        
        grid.toggle_cell(2, 2)
        assert grid.population == 3
    
    def test_population_updates_after_tick(self):
        grid = Grid(5, 5)
        # Blinker pattern (oscillates)
        grid.toggle_cell(2, 1)
        grid.toggle_cell(2, 2)
        grid.toggle_cell(2, 3)
        
        assert grid.population == 3
        grid.tick()
        assert grid.population == 3  # Still 3, but rotated
