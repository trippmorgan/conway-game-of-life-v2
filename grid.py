"""
Grid class for Conway's Game of Life
Handles simulation logic, cell state, and aging
"""
import random
from typing import List


class Grid:
    """Conway's Game of Life grid with B3/S23 rules"""
    
    def __init__(self, cols: int, rows: int) -> None:
        """
        Create a new grid with specified dimensions
        
        Args:
            cols: Number of columns
            rows: Number of rows
        """
        self._cols = cols
        self._rows = rows
        self._cells: List[List[int]] = [[0 for _ in range(rows)] for _ in range(cols)]
        self._ages: List[List[int]] = [[0 for _ in range(rows)] for _ in range(cols)]
        self._generation = 0
    
    def get_cell(self, col: int, row: int) -> int:
        """
        Get the state of a cell (0=dead, 1=alive)
        
        Args:
            col: Column index
            row: Row index
        
        Returns:
            0 if dead, 1 if alive
        """
        return self._cells[col][row]
    
    def get_age(self, col: int, row: int) -> int:
        """
        Get the age of a cell
        
        Args:
            col: Column index
            row: Row index
        
        Returns:
            Age of the cell (0 if dead)
        """
        return self._ages[col][row]
    
    def toggle_cell(self, col: int, row: int) -> None:
        """
        Toggle a cell between alive and dead
        
        Args:
            col: Column index
            row: Row index
        """
        self._cells[col][row] = 1 if self._cells[col][row] == 0 else 0
        self._ages[col][row] = 1 if self._cells[col][row] == 1 else 0
    
    def clear(self) -> None:
        """Clear all cells (set all to dead)"""
        self._cells = [[0 for _ in range(self._rows)] for _ in range(self._cols)]
        self._ages = [[0 for _ in range(self._rows)] for _ in range(self._cols)]
    
    def randomize(self) -> None:
        """Fill grid with random alive/dead cells"""
        for c in range(self._cols):
            for r in range(self._rows):
                state = random.choice([0, 1])
                self._cells[c][r] = state
                self._ages[c][r] = 1 if state else 0
    
    def get_neighbors(self, col: int, row: int) -> int:
        """
        Count live neighbors around a cell (toroidal wrapping)
        
        Args:
            col: Column index
            row: Row index
        
        Returns:
            Number of live neighbors (0-8)
        """
        count = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue
                x = (col + i) % self._cols
                y = (row + j) % self._rows
                count += self._cells[x][y]
        return count
    
    def tick(self) -> None:
        """
        Advance simulation by one generation
        Applies Conway's B3/S23 rules:
        - Birth: dead cell with exactly 3 neighbors becomes alive
        - Death: live cell with <2 or >3 neighbors dies
        - Survival: live cell with 2 or 3 neighbors survives (age increments)
        """
        new_cells: List[List[int]] = [[0 for _ in range(self._rows)] for _ in range(self._cols)]
        new_ages: List[List[int]] = [[0 for _ in range(self._rows)] for _ in range(self._cols)]
        
        for c in range(self._cols):
            for r in range(self._rows):
                state = self._cells[c][r]
                neighbors = self.get_neighbors(c, r)
                
                # Birth rule: dead cell with exactly 3 neighbors
                if state == 0 and neighbors == 3:
                    new_cells[c][r] = 1
                    new_ages[c][r] = 1
                # Death rules: alive cell with <2 or >3 neighbors
                elif state == 1 and (neighbors < 2 or neighbors > 3):
                    new_cells[c][r] = 0
                    new_ages[c][r] = 0
                # Survival: copy state, increment age if alive
                else:
                    new_cells[c][r] = state
                    if state == 1:
                        new_ages[c][r] = self._ages[c][r] + 1
                    else:
                        new_ages[c][r] = 0
        
        self._cells = new_cells
        self._ages = new_ages
        self._generation += 1
    
    @property
    def population(self) -> int:
        """
        Get current population (count of live cells)
        
        Returns:
            Number of live cells
        """
        count = 0
        for c in range(self._cols):
            for r in range(self._rows):
                count += self._cells[c][r]
        return count
    
    @property
    def generation(self) -> int:
        """
        Get current generation number
        
        Returns:
            Generation count (number of ticks)
        """
        return self._generation
    
    @property
    def cols(self) -> int:
        """
        Get number of columns
        
        Returns:
            Number of columns in grid
        """
        return self._cols
    
    @property
    def rows(self) -> int:
        """
        Get number of rows
        
        Returns:
            Number of rows in grid
        """
        return self._rows
