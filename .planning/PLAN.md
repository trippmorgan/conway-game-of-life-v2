# Implementation Plan — Conway Game of Life v2

## Summary
8 tasks in 3 waves
Estimated time: ~25 min (parallel) / ~40 min (sequential)

---

## Wave 1 (parallel — no dependencies)

### Task 1: Grid Class + Core Logic
- **Files:** Create `grid.py`
- **Depends on:** none
- **Description:** Extract simulation logic from main.py into a `Grid` class with methods: `__init__(cols, rows)`, `tick()`, `toggle_cell(col, row)`, `randomize()`, `clear()`, `get_cell(col, row)`, `get_age(col, row)`, `get_neighbors(col, row)`, `population` property, `generation` property. Include cell aging (age increments each tick for living cells). Grid wraps at edges (toroidal).
- **Acceptance Criteria:**
  - [ ] Grid class exists in grid.py
  - [ ] tick() correctly implements Conway rules (B3/S23)
  - [ ] Cell aging tracks age per living cell
  - [ ] Grid wraps at edges
  - [ ] population property returns live cell count
  - [ ] generation property increments on each tick()
- **Test Requirements:**
  - Test birth (dead cell + 3 neighbors → alive)
  - Test death by underpopulation (alive + <2 neighbors → dead)
  - Test death by overpopulation (alive + >3 neighbors → dead)
  - Test survival (alive + 2 or 3 neighbors → alive)
  - Test edge wrapping (cell at 0,0 sees neighbor at max_col, max_row)
  - Test aging (cell alive for 5 ticks has age 5)
  - Test empty grid tick (stays empty)
  - Test full grid tick (most cells die)
- **Context Needed:** Conway's rules (B3/S23), current main.py logic

### Task 2: Glider Gun Pattern Data
- **Files:** Create `patterns.py`
- **Depends on:** none
- **Description:** Create a module with pattern definitions as coordinate lists. Include `GOSPER_GLIDER_GUN` as a list of (col, row) offsets. Include a `place_pattern(grid, pattern, offset_col, offset_row)` function that sets cells alive on a Grid instance (wrapping if near edges).
- **Acceptance Criteria:**
  - [ ] patterns.py exists with GOSPER_GLIDER_GUN coordinates
  - [ ] place_pattern() function works with a Grid instance
  - [ ] Placing near edges wraps correctly
- **Test Requirements:**
  - Test glider gun has correct number of cells (36)
  - Test place_pattern sets cells alive on grid
  - Test edge wrapping when placing near boundary
- **Context Needed:** Gosper glider gun coordinates

---

## Wave 2 (parallel — depends on Wave 1)

### Task 3: Renderer Class
- **Files:** Create `renderer.py`
- **Depends on:** Task 1 (Grid class)
- **Description:** Extract pygame drawing into a `Renderer` class. Constructor takes `screen`, `cell_size`, `font`. Methods: `draw_grid(grid)` draws all cells with age-based coloring, `draw_ui(grid, paused, fps)` draws status bar with generation count, population count, speed, and controls help. Color function: `get_color(age)` same as current (neon blue → purple → hot pink).
- **Acceptance Criteria:**
  - [ ] Renderer class exists in renderer.py
  - [ ] draw_grid() reads from Grid instance (no simulation logic)
  - [ ] draw_ui() shows generation, population, speed, pause status
  - [ ] get_color() matches current color behavior
  - [ ] No simulation logic in renderer.py
- **Test Requirements:**
  - Test get_color() returns expected RGB for age 0, 5, 20
  - Test that Renderer has no import of simulation functions
- **Context Needed:** Grid class interface from Task 1, current color/drawing code

### Task 4: Controls Handler
- **Files:** Create `controls.py`
- **Depends on:** Task 1 (Grid class), Task 2 (patterns)
- **Description:** Create a `Controls` class or `handle_events()` function. Processes pygame events and returns actions. Key mappings: Space=toggle pause, R=randomize, C=clear, G=place glider gun at mouse position, Up/Down arrows=change FPS (cycle through [5, 10, 15, 30, 60]). Mouse click=toggle cell. Returns a dict of actions taken.
- **Acceptance Criteria:**
  - [ ] controls.py handles all key/mouse events
  - [ ] G key places glider gun via patterns.place_pattern()
  - [ ] Up/Down arrows cycle FPS through [5, 10, 15, 30, 60]
  - [ ] Returns structured action results
- **Test Requirements:**
  - Test FPS cycling logic (up from 15 → 30, down from 5 → 5)
  - Test action dispatch mapping
- **Context Needed:** Grid class interface, patterns module, pygame event model

---

## Wave 3 (depends on Wave 2)

### Task 5: Main Entry Point Rewrite
- **Files:** Rewrite `main.py`
- **Depends on:** Task 1, 2, 3, 4
- **Description:** Rewrite main.py to import Grid, Renderer, Controls, and patterns. Main loop: init pygame → create Grid → create Renderer → loop (handle events via Controls, tick Grid if not paused, draw via Renderer). Preserve async structure for pygbag compatibility. Should be <40 lines.
- **Acceptance Criteria:**
  - [ ] main.py is <40 lines
  - [ ] Imports and uses Grid, Renderer, Controls
  - [ ] No simulation or drawing logic in main.py
  - [ ] `python main.py` works identically to original
  - [ ] async structure preserved
- **Test Requirements:**
  - Integration test: main module imports without error
- **Context Needed:** All module interfaces from Tasks 1-4

### Task 6: Type Hints + Docstrings
- **Files:** All `.py` files
- **Depends on:** Task 1, 2, 3, 4, 5
- **Description:** Add type hints to all function signatures and return types. Add docstrings to all classes and public methods. Use Google-style docstrings.
- **Acceptance Criteria:**
  - [ ] All public functions have type hints
  - [ ] All classes and public methods have docstrings
  - [ ] mypy passes with no errors (or minimal ignores)
- **Test Requirements:**
  - Run mypy, verify zero errors
- **Context Needed:** All modules

### Task 7: Test Suite Completion
- **Files:** `tests/test_grid.py`, `tests/test_patterns.py`, `tests/test_renderer.py`
- **Depends on:** Task 1, 2, 3 (tests from earlier tasks consolidated + coverage check)
- **Description:** Ensure test coverage ≥90% on grid.py. Add any missing edge case tests. Add conftest.py with shared fixtures (standard grid sizes, known patterns).
- **Acceptance Criteria:**
  - [ ] pytest passes
  - [ ] Coverage ≥90% on grid.py
  - [ ] Coverage ≥80% on patterns.py
- **Test Requirements:**
  - This IS the test task — run `pytest --cov`
- **Context Needed:** All modules, existing tests from Tasks 1-2

### Task 8: Final Integration Verification
- **Files:** None (verification only)
- **Depends on:** All previous tasks
- **Description:** Run full test suite, verify main.py launches, check all acceptance criteria from SPEC.md.
- **Acceptance Criteria:**
  - [ ] All AC1-AC7 from SPEC.md confirmed
  - [ ] No regressions from original behavior
- **Test Requirements:**
  - Run full pytest suite
  - Manual verification checklist
- **Context Needed:** SPEC.md acceptance criteria
