from __future__ import annotations

import curses
import random
import time
from dataclasses import dataclass
from typing import List, Tuple

from .map_data import EMPTY, PELLET, WALL, load_map

Direction = Tuple[int, int]

DIR_UP: Direction = (-1, 0)
DIR_DOWN: Direction = (1, 0)
DIR_LEFT: Direction = (0, -1)
DIR_RIGHT: Direction = (0, 1)

DIRECTIONS: List[Direction] = [DIR_UP, DIR_DOWN, DIR_LEFT, DIR_RIGHT]

KEY_TO_DIRECTION = {
    curses.KEY_UP: DIR_UP,
    curses.KEY_DOWN: DIR_DOWN,
    curses.KEY_LEFT: DIR_LEFT,
    curses.KEY_RIGHT: DIR_RIGHT,
    ord("w"): DIR_UP,
    ord("W"): DIR_UP,
    ord("s"): DIR_DOWN,
    ord("S"): DIR_DOWN,
    ord("a"): DIR_LEFT,
    ord("A"): DIR_LEFT,
    ord("d"): DIR_RIGHT,
    ord("D"): DIR_RIGHT,
}

QUIT_KEYS = {ord("q"), ord("Q")}

PACMAN_CHAR = "P"
GHOST_CHAR = "G"
COLLIDE_CHAR = "X"

TICK_SECONDS = 0.12


@dataclass
class Entity:
    row: int
    col: int
    direction: Direction


@dataclass
class GameState:
    grid: List[List[str]]
    pacman: Entity
    ghost: Entity
    desired_direction: Direction
    score: int
    pellets_remaining: int
    lives: int
    status: str  # "running", "won", "lost", "quit"


def run(stdscr) -> None:
    try:
        curses.curs_set(0)
    except curses.error:
        pass

    stdscr.nodelay(True)
    stdscr.keypad(True)

    state = init_state()

    while state.status == "running":
        tick_start = time.monotonic()
        key = stdscr.getch()
        if key in QUIT_KEYS:
            state.status = "quit"
            break
        if key != -1:
            state.desired_direction = parse_input(key, state.desired_direction)

        step(state)
        render(stdscr, state)

        elapsed = time.monotonic() - tick_start
        if elapsed < TICK_SECONDS:
            time.sleep(TICK_SECONDS - elapsed)

    if state.status in ("won", "lost"):
        show_end_screen(stdscr, state)


def init_state() -> GameState:
    grid, pac_start, ghost_start, pellets = load_map()
    pacman = Entity(pac_start[0], pac_start[1], (0, 0))
    ghost = Entity(ghost_start[0], ghost_start[1], DIR_RIGHT)
    if not can_move(grid, ghost.row + ghost.direction[0], ghost.col + ghost.direction[1]):
        ghost.direction = (0, 0)
    return GameState(
        grid=grid,
        pacman=pacman,
        ghost=ghost,
        desired_direction=(0, 0),
        score=0,
        pellets_remaining=pellets,
        lives=1,
        status="running",
    )


def parse_input(key: int, current_desired: Direction) -> Direction:
    if key in KEY_TO_DIRECTION:
        return KEY_TO_DIRECTION[key]
    return current_desired


def step(state: GameState) -> None:
    move_pacman(state)
    if collides(state.pacman, state.ghost):
        state.status = "lost"
        state.lives = 0
        return

    eat_pellet(state)
    if state.pellets_remaining == 0:
        state.status = "won"
        return

    move_ghost(state)
    if collides(state.pacman, state.ghost):
        state.status = "lost"
        state.lives = 0


def move_pacman(state: GameState) -> None:
    pacman = state.pacman
    grid = state.grid

    if state.desired_direction != (0, 0):
        dr, dc = state.desired_direction
        if can_move(grid, pacman.row + dr, pacman.col + dc):
            pacman.direction = state.desired_direction

    dr, dc = pacman.direction
    if dr == 0 and dc == 0:
        return

    if can_move(grid, pacman.row + dr, pacman.col + dc):
        pacman.row += dr
        pacman.col += dc


def move_ghost(state: GameState) -> None:
    ghost = state.ghost
    grid = state.grid
    valid = valid_directions(grid, ghost.row, ghost.col)
    if not valid:
        return

    reverse = (-ghost.direction[0], -ghost.direction[1])
    direction = ghost.direction

    if direction not in valid or len(valid) >= 3:
        options = [choice for choice in valid if choice != reverse]
        if not options:
            options = valid
        direction = random.choice(options)

    ghost.direction = direction
    ghost.row += direction[0]
    ghost.col += direction[1]


def eat_pellet(state: GameState) -> None:
    pacman = state.pacman
    if state.grid[pacman.row][pacman.col] == PELLET:
        state.grid[pacman.row][pacman.col] = EMPTY
        state.score += 1
        state.pellets_remaining -= 1


def collides(a: Entity, b: Entity) -> bool:
    return a.row == b.row and a.col == b.col


def valid_directions(grid: List[List[str]], row: int, col: int) -> List[Direction]:
    valid: List[Direction] = []
    for direction in DIRECTIONS:
        dr, dc = direction
        if can_move(grid, row + dr, col + dc):
            valid.append(direction)
    return valid


def can_move(grid: List[List[str]], row: int, col: int) -> bool:
    if row < 0 or row >= len(grid):
        return False
    if col < 0 or col >= len(grid[0]):
        return False
    return grid[row][col] != WALL


def render(stdscr, state: GameState) -> None:
    stdscr.erase()
    max_y, max_x = stdscr.getmaxyx()
    hud = f"Score: {state.score}  Pellets: {state.pellets_remaining}  Lives: {state.lives}  (q to quit)"

    try:
        stdscr.addstr(0, 0, hud[: max_x - 1])
    except curses.error:
        pass

    for row_index, row in enumerate(state.grid):
        screen_row = row_index + 1
        if screen_row >= max_y:
            break
        row_chars = list(row)
        if state.pacman.row == row_index and state.pacman.col < len(row_chars):
            row_chars[state.pacman.col] = PACMAN_CHAR
        if state.ghost.row == row_index and state.ghost.col < len(row_chars):
            if state.pacman.row == row_index and state.pacman.col == state.ghost.col:
                row_chars[state.ghost.col] = COLLIDE_CHAR
            else:
                row_chars[state.ghost.col] = GHOST_CHAR
        line = "".join(row_chars)
        try:
            stdscr.addstr(screen_row, 0, line[: max_x - 1])
        except curses.error:
            pass

    stdscr.refresh()


def show_end_screen(stdscr, state: GameState) -> None:
    stdscr.nodelay(False)
    stdscr.erase()
    if state.status == "won":
        message = "You win! Press any key to exit."
    else:
        message = "Game over! Press any key to exit."

    try:
        stdscr.addstr(0, 0, message)
    except curses.error:
        pass
    stdscr.refresh()
    stdscr.getch()
