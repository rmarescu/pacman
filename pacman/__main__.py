import curses

from .game import run


def main() -> None:
    curses.wrapper(run)


if __name__ == "__main__":
    main()
