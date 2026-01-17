---
title: Build console Pacman MVP
category: plan
status: Active
summary: Implement a minimal console Pacman game with one level, one ghost, and basic scoring using Python and curses.
created_at: 2026-01-16
updated_at: 2026-01-16
related_docs:
  - docs/scope/2026-01-16-console-pacman-mvp.md
read_when: Before implementing or modifying the console Pacman MVP.
---

# Build console Pacman MVP

This implementation plan is a living document. The sections `Progress`, `Surprises & Discoveries`, `Decision Log`, and `Outcomes & Retrospective` must be kept up to date as work proceeds.

No PLANS.md file exists in this repo. If one is added later, this plan must be maintained in accordance with it.

## Purpose / Big Picture

After this change, a user can run `python3 -m pacman` from the repository root to play a minimal Pacman-like game in the terminal. This plan implements the MVP scope in `docs/scope/2026-01-16-console-pacman-mvp.md`. The game renders a fixed ASCII maze, accepts arrow keys or WASD, tracks score from pellets, and ends on win (all pellets collected) or loss (ghost collision).

## Progress

- [x] (2026-01-17 01:49Z) Create the `pacman/` package and entry point that initializes `curses` and starts the game loop.
- [x] (2026-01-17 01:49Z) Define the map layout and parsing helpers in `pacman/map_data.py`.
- [x] (2026-01-17 01:49Z) Implement core game state, movement, and pellet logic in `pacman/game.py`.
- [x] (2026-01-17 01:49Z) Implement ghost movement, collision detection, and win/loss rules.
- [x] (2026-01-17 01:49Z) Render the HUD and grid each tick and add a clean quit path.
- [ ] (2026-01-17 01:49Z) Validate a manual playthrough and record any issues (completed: `python3 -m py_compile pacman/__main__.py pacman/game.py pacman/map_data.py` and a `step()` smoke check; remaining: interactive run in a real terminal).

## Surprises & Discoveries

None observed during implementation.

## Decision Log

- Decision: Use Python 3 standard library with `curses` for input and rendering.<br>
  Rationale: Keeps MVP dependency-free and supports non-blocking input on macOS/Linux.<br>
  Date: 2026-01-17 01:41Z (2026-01-16 17:41 PST) / Codex
- Decision: Implement a single static level with one ghost using simple random movement at intersections.<br>
  Rationale: Minimizes complexity while delivering a playable game loop.<br>
  Date: 2026-01-17 01:41Z (2026-01-16 17:41 PST) / Codex
- Decision: Render by clearing and redrawing the full grid each tick.<br>
  Rationale: Simplifies rendering logic and is acceptable for small grids.<br>
  Date: 2026-01-17 01:41Z (2026-01-16 17:41 PST) / Codex
- Decision: Use a fixed tick duration of 0.12 seconds and 1 point per pellet.<br>
  Rationale: Keeps pacing readable in a terminal while keeping scoring simple.<br>
  Date: 2026-01-17 01:49Z (2026-01-16 17:49 PST) / Codex
- Decision: Embed the MVP map directly in `pacman/map_data.py` using ASCII symbols.<br>
  Rationale: Avoids file I/O and keeps the MVP self-contained.<br>
  Date: 2026-01-17 01:49Z (2026-01-16 17:49 PST) / Codex

## Outcomes & Retrospective

Outcome: Implemented the console Pacman MVP as a Python package with a curses-based game loop, a static ASCII map, pellet scoring, and a simple ghost AI. Verified module compilation and a headless `step()` smoke check; interactive playthrough remains to be run in a real terminal.

## Audit Log

- Change: Initial implementation plan drafted.<br>
  Rationale: Provide a self-contained guide for building the console Pacman MVP.<br>
  Date: 2026-01-17 01:41Z (2026-01-16 17:41 PST) / Codex
- Change: Updated progress, decisions, and outcomes after implementing the MVP code.<br>
  Rationale: Record implementation status and remaining interactive validation step.<br>
  Date: 2026-01-17 01:49Z (2026-01-16 17:49 PST) / Codex
- Change: Added a non-interactive smoke check and clarified validation expectations.<br>
  Rationale: Provide a safe verification path when a real terminal is unavailable.<br>
  Date: 2026-01-17 01:49Z (2026-01-16 17:49 PST) / Codex

## Context and Orientation

The repository currently contains documentation only and no application code. This plan implements the MVP defined in `docs/scope/2026-01-16-console-pacman-mvp.md`. The MVP will be implemented as a small Python package named `pacman` at the repository root. A "tile" is one grid cell that holds a wall, pellet, or empty space. A "tick" is one fixed time step in the game loop. An "entity" is either Pacman or the ghost and has a position and direction.

## Plan of Work

Create the `pacman` package with `__init__.py` and `__main__.py`. The entry point should call `curses.wrapper` and delegate to a `run(stdscr)` function in `pacman/game.py`, ensuring terminal state is restored on exit.

Add `pacman/map_data.py` with a small ASCII map. Use `#` for walls, `.` for pellets, a single `P` for Pacman's start, and a single `G` for the ghost's start. Provide a helper that parses the map into a mutable grid, returns the start positions, and counts pellets.

Implement `pacman/game.py` with data classes for game state and entities, movement helpers, and the main loop. Each tick should read a key, update the desired direction, move Pacman one tile if possible, move the ghost one tile, apply pellet collection, and check win/loss. Use a fixed tick duration such as 0.1 seconds. Render by clearing the screen, drawing the HUD, drawing the grid, and refreshing.

Add a simple ghost AI that continues in its current direction unless blocked, and chooses a random valid direction when it reaches an intersection or a wall. If possible, avoid reversing direction unless no other move is valid. End the game when the ghost occupies the same tile as Pacman or when pellets reach zero, and show a short message before exiting on keypress.

## Concrete Steps

From the repository root (`/Users/rmarescu/code/rmarescu/pacman`), create the `pacman/` directory and add the module files described in the plan of work. Ensure `__main__.py` can be executed with `python3 -m pacman` and that it calls into `pacman/game.py`.

After implementing the modules, run `python3 -m pacman`. Expect the terminal to clear and show a HUD line with score and remaining pellets, followed by the ASCII map with a `P` for Pacman and a `G` for the ghost. Movement keys should update Pacman's position and reduce pellet count when dots are consumed.

If you need a non-interactive smoke check, run the module compile and a single logic step:

    python3 -m py_compile pacman/__main__.py pacman/game.py pacman/map_data.py
    python3 - <<'PY'
    from pacman.game import init_state, step
    state = init_state()
    step(state)
    print(state.pacman.row, state.pacman.col, state.score, state.pellets_remaining, state.status)
    PY

## Validation and Acceptance

Run `python3 -m pacman` from the repository root in a real terminal. Acceptance is met when the map renders, Pacman moves with arrow keys or WASD, pellets disappear when collected and the score increments, collision with the ghost ends the game with a loss message, and clearing all pellets ends the game with a win message. Quit should exit cleanly without leaving the terminal in a broken state.

## Idempotence and Recovery

The steps are safe to repeat; re-running the game should not alter repository state beyond code edits. If the terminal is left in an odd state after a crash, run `reset` or `stty sane` and rerun the game.

## Artifacts and Notes

Example map layout (each line is one row):

  ####################
  #........##........#
  #.##.###.##.###.##.#
  #P#..............#G#
  #.##.#.######.#.##.#
  #....#....##....#..#
  ####################

Key mapping: arrow keys or WASD move Pacman; `q` quits immediately.

## Interfaces and Dependencies

Use Python 3 standard library modules: `curses`, `time`, `random`, and `dataclasses`. In `pacman/game.py`, define small, explicit interfaces so the logic remains testable. For example:

    @dataclass
    class Entity:
        row: int
        col: int
        direction: tuple[int, int]

    @dataclass
    class GameState:
        grid: list[list[str]]
        pacman: Entity
        ghost: Entity
        score: int
        pellets_remaining: int
        status: str  # "running", "won", "lost"

    def run(stdscr) -> None:
        ...

    def parse_input(key: int, current_direction: tuple[int, int]) -> tuple[int, int]:
        ...

    def can_move(grid: list[list[str]], row: int, col: int) -> bool:
        ...

    def step(state: GameState, desired_direction: tuple[int, int]) -> None:
        ...

Keep constants for tile symbols and direction vectors in `pacman/game.py` or a small `pacman/constants.py` module if it improves readability. If you add `pacman/constants.py`, update `__main__.py` imports accordingly.
