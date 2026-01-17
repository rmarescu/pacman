---
title: Console Pacman MVP scope
category: scope
status: Active
summary: Defines the MVP behavior, boundaries, and data for a console-based Pacman game.
created_at: 2026-01-16
updated_at: 2026-01-16
related_docs:
  - docs/research/2026-01-16-console-pacman-mvp.md
  - docs/plans/2026-01-16-console-pacman-mvp.md
read_when: Before implementing or changing the console Pacman MVP.
---

# Console Pacman MVP scope

## Purpose and outcomes

Players can run a terminal command and play a minimal Pacman-like game. The game renders a static grid, accepts arrow keys or WASD for movement, tracks score from pellets, and ends with a win when all pellets are collected or a loss when the ghost collides with Pacman.

## Scope boundaries

### In scope

- Single static level defined as ASCII tiles in code.
- Pacman movement on a grid, one tile per tick.
- Pellets that increment score and are removed when collected.
- One ghost with simple movement logic (random choice at intersections).
- Collision detection between Pacman and the ghost.
- Win condition when all pellets are collected.
- Loss condition on ghost collision.
- Basic HUD with score and remaining lives (single life is acceptable for MVP).
- Quit key to exit cleanly.

### Out of scope

- Multiple levels, level progression, or map loading from external files.
- Advanced ghost AI (pathfinding, targeting, scatter/chase modes).
- Power pellets, frightened mode, or bonus items.
- Audio, color themes, or animations beyond basic character rendering.
- High score persistence or save files.
- Windows terminal compatibility or packaging/distribution workflows.

### Deferred

- Additional ghosts and distinct ghost behaviors.
- Power pellets and timed power mode.
- Tunnels and wraparound mechanics.
- Difficulty settings or speed scaling.

## Principles and constraints

- Use only Python 3 standard library modules.
- Use `curses` for input and rendering on macOS/Linux.
- Keep the game loop deterministic with a fixed tick duration.
- Restore terminal state on exit, even on errors.
- Keep map dimensions within a typical 80x24 terminal.

## Workflow

Start the program, show the map and HUD, then iterate through the loop: read input, update positions and game state, render the grid, and check win/loss. On win or loss, show a message and exit after a keypress.

## Data model and interfaces

The core state includes a grid of tiles (wall, empty, pellet), Pacman and ghost positions with their current directions, a score counter, remaining pellets count, and a game status flag (running, won, lost). Input updates Pacman's desired direction, and the update step resolves movement based on blocked tiles.

## Integrations and dependencies

Python 3 standard library only, primarily `curses` for terminal handling, plus `time` and `random` for ticking and ghost movement.

## Implementation Plans

docs/plans/2026-01-16-console-pacman-mvp.md (status: Active)

## Change Log

- Change: Initial scope definition for the console Pacman MVP.<br>
  Rationale: Translate research decisions into a stable, actionable scope.<br>
  Date: 2026-01-17 01:41Z (2026-01-16 17:41 PST) / Codex
