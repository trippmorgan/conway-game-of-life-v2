# Project: Conway Game of Life v2

## Goal
Refactor the existing single-file Conway Game of Life into a well-structured, testable, modular codebase with new features — demonstrating the Jarvis Development Methodology.

## Current State
- Single `main.py` (129 lines, pygame, async)
- Cell aging with color gradients (neon blue → purple → hot pink)
- Controls: Space (pause), R (random), C (clear), Click (toggle)
- 80x60 grid, 15 FPS
- No tests, no modules, no separation of concerns

## Requirements (v1)

### Architecture
- [ ] R1: Separate into modules: `grid.py` (simulation logic), `renderer.py` (pygame drawing), `controls.py` (input handling), `main.py` (entry point)
- [ ] R2: Grid class with `tick()`, `toggle_cell()`, `randomize()`, `clear()` methods
- [ ] R3: Renderer class that takes a Grid and draws it (decoupled from simulation)
- [ ] R4: All simulation logic must be testable without pygame

### New Features
- [ ] R5: Generation counter displayed on screen
- [ ] R6: Population counter (live cells) displayed on screen
- [ ] R7: Speed control (up/down arrows change FPS: 5, 10, 15, 30, 60)
- [ ] R8: Glider gun preset (press G to place a Gosper glider gun at cursor)

### Quality
- [ ] R9: Unit tests for Grid class (birth, death, survival, edge wrapping)
- [ ] R10: Unit tests for cell aging logic
- [ ] R11: Type hints on all public functions
- [ ] R12: Docstrings on all classes and public methods

## Requirements (v2 — Future)
- Save/load patterns (RLE format)
- Zoom in/out
- Multiple color schemes
- Pattern library (spaceships, oscillators)

## Out of Scope
- Web deployment (pygbag)
- Sound effects
- Networking/multiplayer

## Constraints
- Python 3.10+
- Pygame 2.x
- Must remain runnable as `python main.py`
- Must work headless for tests (no display required for grid logic)

## Edge Cases
- Grid wrapping: cells at edges must correctly count neighbors across boundaries
- Empty grid: tick() on empty grid should remain empty
- Full grid: all cells alive → most should die (overpopulation)
- Glider gun placement near edge: should wrap or clip gracefully

## Acceptance Criteria
- [ ] AC1: `python -m pytest tests/` passes with ≥90% coverage on grid.py
- [ ] AC2: `python main.py` launches and runs identically to current behavior
- [ ] AC3: Generation and population counters update each tick
- [ ] AC4: Arrow keys change simulation speed visibly
- [ ] AC5: Press G places a working glider gun that produces gliders
- [ ] AC6: All modules have type hints and docstrings
- [ ] AC7: No simulation logic in renderer.py or main.py
