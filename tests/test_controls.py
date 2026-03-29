"""Tests for controls.py input handling."""
import pytest
from unittest.mock import MagicMock, Mock
import pygame
from controls import (
    handle_events,
    get_fps_from_index,
    clamp_fps_index,
    FPS_OPTIONS
)


class TestFPSHelpers:
    """Test FPS cycling logic."""
    
    def test_fps_options_values(self):
        """Verify FPS_OPTIONS has expected values."""
        assert FPS_OPTIONS == [5, 10, 15, 30, 60]
    
    def test_get_fps_from_index_valid(self):
        """Test get_fps_from_index returns correct values."""
        assert get_fps_from_index(0) == 5
        assert get_fps_from_index(1) == 10
        assert get_fps_from_index(2) == 15
        assert get_fps_from_index(3) == 30
        assert get_fps_from_index(4) == 60
    
    def test_clamp_fps_index_up_within_bounds(self):
        """Test incrementing FPS index stays within bounds."""
        assert clamp_fps_index(0, 1) == 1
        assert clamp_fps_index(1, 1) == 2
        assert clamp_fps_index(2, 1) == 3
        assert clamp_fps_index(3, 1) == 4
    
    def test_clamp_fps_index_down_within_bounds(self):
        """Test decrementing FPS index stays within bounds."""
        assert clamp_fps_index(4, -1) == 3
        assert clamp_fps_index(3, -1) == 2
        assert clamp_fps_index(2, -1) == 1
        assert clamp_fps_index(1, -1) == 0
    
    def test_clamp_fps_index_up_at_max(self):
        """Test incrementing at max index clamps to max."""
        assert clamp_fps_index(4, 1) == 4
        assert clamp_fps_index(4, 5) == 4  # Large delta still clamps
    
    def test_clamp_fps_index_down_at_min(self):
        """Test decrementing at min index clamps to min."""
        assert clamp_fps_index(0, -1) == 0
        assert clamp_fps_index(0, -5) == 0  # Large negative delta still clamps
    
    def test_clamp_fps_index_no_change(self):
        """Test zero delta doesn't change index."""
        assert clamp_fps_index(2, 0) == 2
        assert clamp_fps_index(0, 0) == 0
        assert clamp_fps_index(4, 0) == 4


class TestHandleEventsQuit:
    """Test QUIT event handling."""
    
    def test_quit_event(self):
        """Test QUIT event sets quit flag."""
        events = [Mock(type=pygame.QUIT)]
        result = handle_events(events, cell_size=10)
        assert result["quit"] is True
    
    def test_no_quit_event(self):
        """Test absence of QUIT event leaves quit False."""
        events = []
        result = handle_events(events, cell_size=10)
        assert result["quit"] is False


class TestHandleEventsKeyboard:
    """Test keyboard event handling."""
    
    def test_space_toggle_pause(self):
        """Test Space key toggles pause."""
        events = [Mock(type=pygame.KEYDOWN, key=pygame.K_SPACE)]
        result = handle_events(events, cell_size=10)
        assert result["toggle_pause"] is True
    
    def test_r_randomize(self):
        """Test R key triggers randomize."""
        events = [Mock(type=pygame.KEYDOWN, key=pygame.K_r)]
        result = handle_events(events, cell_size=10)
        assert result["randomize"] is True
    
    def test_c_clear(self):
        """Test C key triggers clear."""
        events = [Mock(type=pygame.KEYDOWN, key=pygame.K_c)]
        result = handle_events(events, cell_size=10)
        assert result["clear"] is True
    
    def test_up_arrow_speed_increase(self):
        """Test Up arrow increases speed."""
        events = [Mock(type=pygame.KEYDOWN, key=pygame.K_UP)]
        result = handle_events(events, cell_size=10)
        assert result["speed_change"] == 1
    
    def test_down_arrow_speed_decrease(self):
        """Test Down arrow decreases speed."""
        events = [Mock(type=pygame.KEYDOWN, key=pygame.K_DOWN)]
        result = handle_events(events, cell_size=10)
        assert result["speed_change"] == -1
    
    def test_no_keyboard_events(self):
        """Test default keyboard states when no keys pressed."""
        events = []
        result = handle_events(events, cell_size=10)
        assert result["toggle_pause"] is False
        assert result["randomize"] is False
        assert result["clear"] is False
        assert result["speed_change"] == 0


class TestHandleEventsGliderGun:
    """Test glider gun placement with G key."""
    
    def test_g_key_with_mouse_position(self):
        """Test G key places glider gun at mouse position."""
        # Mock pygame.mouse.get_pos
        pygame.mouse.get_pos = Mock(return_value=(100, 50))
        events = [Mock(type=pygame.KEYDOWN, key=pygame.K_g)]
        
        result = handle_events(events, cell_size=10)
        
        # Mouse at (100, 50), cell_size=10 → grid coords (10, 5)
        assert result["place_glider_gun"] == (10, 5)
    
    def test_no_g_key(self):
        """Test glider gun is None when G not pressed."""
        events = []
        result = handle_events(events, cell_size=10)
        assert result["place_glider_gun"] is None
    
    def test_g_key_different_cell_size(self):
        """Test G key with different cell size."""
        pygame.mouse.get_pos = Mock(return_value=(75, 125))
        events = [Mock(type=pygame.KEYDOWN, key=pygame.K_g)]
        
        result = handle_events(events, cell_size=25)
        
        # Mouse at (75, 125), cell_size=25 → grid coords (3, 5)
        assert result["place_glider_gun"] == (3, 5)


class TestHandleEventsMouseClick:
    """Test mouse click cell toggling."""
    
    def test_left_click_toggle_cell(self):
        """Test left mouse click toggles cell."""
        events = [Mock(type=pygame.MOUSEBUTTONDOWN, button=1, pos=(80, 60))]
        result = handle_events(events, cell_size=10)
        
        # pos (80, 60), cell_size=10 → grid coords (8, 6)
        assert result["toggle_cell"] == (8, 6)
    
    def test_no_mouse_click(self):
        """Test toggle_cell is None when no click."""
        events = []
        result = handle_events(events, cell_size=10)
        assert result["toggle_cell"] is None
    
    def test_mouse_click_different_cell_size(self):
        """Test mouse click with different cell size."""
        events = [Mock(type=pygame.MOUSEBUTTONDOWN, button=1, pos=(100, 150))]
        result = handle_events(events, cell_size=20)
        
        # pos (100, 150), cell_size=20 → grid coords (5, 7)
        assert result["toggle_cell"] == (5, 7)
    
    def test_mouse_click_at_origin(self):
        """Test mouse click at (0, 0)."""
        events = [Mock(type=pygame.MOUSEBUTTONDOWN, button=1, pos=(0, 0))]
        result = handle_events(events, cell_size=10)
        assert result["toggle_cell"] == (0, 0)


class TestHandleEventsMultipleEvents:
    """Test handling multiple events in one frame."""
    
    def test_multiple_keyboard_events(self):
        """Test multiple keyboard events processed correctly."""
        events = [
            Mock(type=pygame.KEYDOWN, key=pygame.K_SPACE),
            Mock(type=pygame.KEYDOWN, key=pygame.K_UP)
        ]
        result = handle_events(events, cell_size=10)
        
        assert result["toggle_pause"] is True
        assert result["speed_change"] == 1
    
    def test_keyboard_and_mouse(self):
        """Test keyboard and mouse events together."""
        pygame.mouse.get_pos = Mock(return_value=(50, 50))
        events = [
            Mock(type=pygame.KEYDOWN, key=pygame.K_r),
            Mock(type=pygame.KEYDOWN, key=pygame.K_g)
        ]
        result = handle_events(events, cell_size=10)
        
        assert result["randomize"] is True
        assert result["place_glider_gun"] == (5, 5)
    
    def test_quit_with_other_events(self):
        """Test QUIT event processed alongside others."""
        events = [
            Mock(type=pygame.QUIT),
            Mock(type=pygame.KEYDOWN, key=pygame.K_SPACE)
        ]
        result = handle_events(events, cell_size=10)
        
        assert result["quit"] is True
        assert result["toggle_pause"] is True


class TestHandleEventsReturnStructure:
    """Test the return dict has all expected keys."""
    
    def test_return_dict_has_all_keys(self):
        """Test return dict contains all required keys."""
        events = []
        result = handle_events(events, cell_size=10)
        
        expected_keys = {
            "quit", "toggle_pause", "randomize", "clear",
            "place_glider_gun", "toggle_cell", "speed_change"
        }
        assert set(result.keys()) == expected_keys
    
    def test_default_values(self):
        """Test all default values are correct for empty events."""
        events = []
        result = handle_events(events, cell_size=10)
        
        assert result["quit"] is False
        assert result["toggle_pause"] is False
        assert result["randomize"] is False
        assert result["clear"] is False
        assert result["place_glider_gun"] is None
        assert result["toggle_cell"] is None
        assert result["speed_change"] == 0
