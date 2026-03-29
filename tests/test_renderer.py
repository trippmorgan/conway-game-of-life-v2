"""
Tests for the Renderer class
"""
import pytest
from unittest.mock import Mock, MagicMock, call
import sys

# Mock pygame before importing renderer
sys.modules['pygame'] = MagicMock()

from renderer import Renderer


class TestGetColor:
    """Tests for the get_color static/class method"""
    
    def test_get_color_age_0(self):
        """Test color for age 0 (newborn cell)"""
        color = Renderer.get_color(0)
        # r = min(255, 50 + 0 * 8) = 50
        # g = max(50, 200 - 0 * 5) = 200
        # b = min(255, 255 - (0 % 20)) = 255
        assert color == (50, 200, 255)
    
    def test_get_color_age_5(self):
        """Test color for age 5"""
        color = Renderer.get_color(5)
        # r = min(255, 50 + 5 * 8) = 90
        # g = max(50, 200 - 5 * 5) = 175
        # b = min(255, 255 - (5 % 20)) = 250
        assert color == (90, 175, 250)
    
    def test_get_color_age_20(self):
        """Test color for age 20"""
        color = Renderer.get_color(20)
        # r = min(255, 50 + 20 * 8) = 210
        # g = max(50, 200 - 20 * 5) = 100
        # b = min(255, 255 - (20 % 20)) = 255
        assert color == (210, 100, 255)
    
    def test_get_color_clamping(self):
        """Test that colors are properly clamped to valid RGB range"""
        color = Renderer.get_color(100)
        r, g, b = color
        assert 0 <= r <= 255
        assert 0 <= g <= 255
        assert 0 <= b <= 255


class TestRendererInit:
    """Tests for Renderer initialization"""
    
    def test_init_stores_references(self):
        """Test that __init__ properly stores screen, cell_size, and font"""
        mock_screen = Mock()
        mock_font = Mock()
        cell_size = 10
        
        renderer = Renderer(mock_screen, cell_size, mock_font)
        
        assert renderer.screen == mock_screen
        assert renderer.cell_size == cell_size
        assert renderer.font == mock_font


class TestDrawGrid:
    """Tests for draw_grid method"""
    
    def test_draw_grid_uses_duck_typing(self):
        """Test that draw_grid works with any object that has the grid interface"""
        # Create a mock grid that acts like Grid but isn't imported from grid module
        mock_grid = Mock()
        mock_grid.cols = 3
        mock_grid.rows = 2
        mock_grid.get_cell = Mock(side_effect=lambda c, r: 1 if (c + r) % 2 == 0 else 0)
        mock_grid.get_age = Mock(side_effect=lambda c, r: c + r)
        
        mock_screen = Mock()
        mock_font = Mock()
        
        renderer = Renderer(mock_screen, 10, mock_font)
        renderer.draw_grid(mock_grid)
        
        # Verify grid methods were called
        assert mock_grid.get_cell.called
        assert mock_grid.get_age.called
    
    def test_draw_grid_calls_pygame_draw(self):
        """Test that draw_grid makes appropriate pygame draw calls"""
        mock_grid = Mock()
        mock_grid.cols = 2
        mock_grid.rows = 2
        mock_grid.get_cell = Mock(return_value=1)
        mock_grid.get_age = Mock(return_value=5)
        
        mock_screen = Mock()
        mock_font = Mock()
        
        renderer = Renderer(mock_screen, 20, mock_font)
        
        # Import pygame mock to verify calls
        import pygame
        
        renderer.draw_grid(mock_grid)
        
        # Should have called pygame.draw.rect for cells
        assert pygame.draw.rect.called or mock_screen.fill.called


class TestDrawUI:
    """Tests for draw_ui method"""
    
    def test_draw_ui_shows_running_when_not_paused(self):
        """Test that UI shows RUNNING when paused=False"""
        mock_grid = Mock()
        mock_grid.generation = 42
        mock_grid.population = 156
        
        mock_screen = Mock()
        mock_screen.get_height = Mock(return_value=600)
        mock_screen.get_width = Mock(return_value=800)
        mock_font = Mock()
        mock_surface = Mock()
        mock_font.render = Mock(return_value=mock_surface)
        
        renderer = Renderer(mock_screen, 10, mock_font)
        renderer.draw_ui(mock_grid, paused=False, fps=15)
        
        # Check that font.render was called with a string containing RUNNING
        calls = mock_font.render.call_args_list
        assert any('RUNNING' in str(call) for call in calls)
    
    def test_draw_ui_shows_paused_when_paused(self):
        """Test that UI shows PAUSED when paused=True"""
        mock_grid = Mock()
        mock_grid.generation = 10
        mock_grid.population = 50
        
        mock_screen = Mock()
        mock_screen.get_height = Mock(return_value=600)
        mock_screen.get_width = Mock(return_value=800)
        mock_font = Mock()
        mock_surface = Mock()
        mock_font.render = Mock(return_value=mock_surface)
        
        renderer = Renderer(mock_screen, 10, mock_font)
        renderer.draw_ui(mock_grid, paused=True, fps=30)
        
        # Check that font.render was called with a string containing PAUSED
        calls = mock_font.render.call_args_list
        assert any('PAUSED' in str(call) for call in calls)
    
    def test_draw_ui_displays_generation(self):
        """Test that UI displays generation count"""
        mock_grid = Mock()
        mock_grid.generation = 123
        mock_grid.population = 50
        
        mock_screen = Mock()
        mock_screen.get_height = Mock(return_value=600)
        mock_screen.get_width = Mock(return_value=800)
        mock_font = Mock()
        mock_surface = Mock()
        mock_font.render = Mock(return_value=mock_surface)
        
        renderer = Renderer(mock_screen, 10, mock_font)
        renderer.draw_ui(mock_grid, paused=False, fps=15)
        
        # Check that generation appears in rendered text
        calls = mock_font.render.call_args_list
        assert any('123' in str(call) for call in calls)
    
    def test_draw_ui_displays_population(self):
        """Test that UI displays population count"""
        mock_grid = Mock()
        mock_grid.generation = 10
        mock_grid.population = 999
        
        mock_screen = Mock()
        mock_screen.get_height = Mock(return_value=600)
        mock_screen.get_width = Mock(return_value=800)
        mock_font = Mock()
        mock_surface = Mock()
        mock_font.render = Mock(return_value=mock_surface)
        
        renderer = Renderer(mock_screen, 10, mock_font)
        renderer.draw_ui(mock_grid, paused=False, fps=15)
        
        # Check that population appears in rendered text
        calls = mock_font.render.call_args_list
        assert any('999' in str(call) for call in calls)
    
    def test_draw_ui_displays_fps(self):
        """Test that UI displays current FPS"""
        mock_grid = Mock()
        mock_grid.generation = 10
        mock_grid.population = 50
        
        mock_screen = Mock()
        mock_screen.get_height = Mock(return_value=600)
        mock_screen.get_width = Mock(return_value=800)
        mock_font = Mock()
        mock_surface = Mock()
        mock_font.render = Mock(return_value=mock_surface)
        
        renderer = Renderer(mock_screen, 10, mock_font)
        renderer.draw_ui(mock_grid, paused=False, fps=60)
        
        # Check that FPS appears in rendered text
        calls = mock_font.render.call_args_list
        assert any('60' in str(call) for call in calls)


class TestRendererDoesNotImportGrid:
    """Test that renderer module does not import grid module"""
    
    def test_no_grid_import(self):
        """Verify renderer.py does not import from grid module"""
        import renderer
        import inspect
        
        source = inspect.getsource(renderer)
        
        # Check that source doesn't contain "from grid import" or "import grid"
        assert 'from grid import' not in source
        assert 'import grid' not in source.replace('# import grid', '')
