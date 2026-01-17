---
title: Console Pacman MVP research
category: research
status: Superseded 2026-01-16
summary: Decide the minimal approach for a console-based Pacman MVP, including input handling and rendering.
created_at: 2026-01-16
updated_at: 2026-01-16
related_docs:
  - docs/scope/2026-01-16-console-pacman-mvp.md
  - docs/plans/2026-01-16-console-pacman-mvp.md
read_when: Before scoping or implementing the console Pacman MVP.
---

# Console Pacman MVP research

## Purpose

Decide the smallest viable technical approach and feature set for a console Pacman MVP so we can lock scope and produce a self-contained implementation plan.

## Context and constraints

The repository contains no game code yet. The MVP must run in a terminal, be easy to execute on macOS/Linux, and avoid external dependencies. The experience should be a playable, grid-based Pacman-like loop with minimal rules. The implementation should prioritize clarity and simplicity over performance or fidelity.

## First-principles reasoning

Facts:
- Terminal UIs are character grids, so a tile-based game maps naturally to rows and columns.
- Playability requires non-blocking input and periodic screen updates.
- MVP scope should minimize dependencies, configuration, and feature complexity.

Assumptions (and how to validate them):
- Python 3 is available in the environment; validate by running `python3 --version`.
- The standard library `curses` module is available on macOS/Linux; validate with `python3 -c "import curses"`.
- A full redraw per tick is acceptable at small grid sizes; validate by running a simple redraw loop and checking for flicker.

## Options considered

### Input handling

Option A: `curses` with `nodelay`, `keypad`, and `getch`.
Pros: Standard library, handles arrow keys, built-in cleanup. Cons: Not bundled on Windows, requires learning `curses` APIs.

Option B: Raw terminal input with `termios`, `tty`, and `select`.
Pros: No `curses` dependency, more control. Cons: More manual setup and cleanup, more error-prone.

Option C: External libraries (for example `blessed` or `readchar`).
Pros: Simpler APIs. Cons: Adds dependencies and installation steps, not ideal for MVP.

### Rendering

Option A: `curses` full redraw each tick using `clear` and `addstr`.
Pros: Simple and reliable for small grids. Cons: Potential flicker on large grids (unlikely for MVP).

Option B: ANSI escape codes to clear and reposition cursor.
Pros: Works without `curses`. Cons: Manual screen management and still need input handling.

Option C: Partial redraw (only changed tiles).
Pros: Efficient and smoother. Cons: Adds complexity that is unnecessary for MVP.

## Recommendation

Use Python 3 with the standard library `curses` module. Handle input via non-blocking `getch` with `nodelay` and `keypad` enabled. Render the entire grid each tick using `clear` and `addstr`. Keep the game as a single, static level with one ghost using simple random movement at intersections.

## Outcomes

A clear decision on the minimal tech approach and MVP features, captured in a scope doc and a self-contained implementation plan. Success is recognized when those docs exist and the docs index links the research to its downstream scope and plan.

## Impacts and follow-up

- Create `docs/scope/2026-01-16-console-pacman-mvp.md` capturing the locked MVP scope.
- Create `docs/plans/2026-01-16-console-pacman-mvp.md` describing the implementation steps.
- Update `docs/README.md` to link the research, scope, and plan docs.

## Open questions and exit criteria

Open questions:
- None. Decisions are captured in the Decision Log and reflected in the scope and plan docs.

Exit criteria:
- Scope doc reflects the recommended approach and explicitly defines in-scope and out-of-scope features.
- Implementation plan is created and fully self-contained.
- Docs index links the research, scope, and plan chain.

## Decision Log

- Decision: Use Python 3 with the standard library `curses` module on macOS/Linux for input and rendering.<br>
  Rationale: It is dependency-free, supports non-blocking input, and keeps MVP setup minimal.<br>
  Date: 2026-01-17 01:41Z (2026-01-16 17:41 PST) / Codex
- Decision: Render the full grid each tick using `curses` `clear` and `addstr`.<br>
  Rationale: The grid is small and this approach keeps rendering logic simple and reliable.<br>
  Date: 2026-01-17 01:41Z (2026-01-16 17:41 PST) / Codex
- Decision: MVP scope includes a single static level, pellet collection, basic scoring, and one ghost with simple movement; power pellets and extra ghosts are deferred.<br>
  Rationale: These elements produce a playable game loop with the least complexity.<br>
  Date: 2026-01-17 01:41Z (2026-01-16 17:41 PST) / Codex

## Change Log

- Change: Initial research doc created with MVP recommendations and options.<br>
  Rationale: Capture the decisions needed to proceed to scope and implementation planning.<br>
  Date: 2026-01-17 01:41Z (2026-01-16 17:41 PST) / Codex
- Change: Marked research as superseded after creating downstream scope and plan docs.<br>
  Rationale: Decisions are now captured in `docs/scope/2026-01-16-console-pacman-mvp.md` and implemented via `docs/plans/2026-01-16-console-pacman-mvp.md`.<br>
  Date: 2026-01-17 01:49Z (2026-01-16 17:49 PST) / Codex
