# Board dimensions (standard Connect 4 is 6x7)
ROWS: int = 6
COLS: int = 7

# Number of consecutive pieces needed to win
WIN_LENGTH: int = 4

# Player configurations (symbol, name)
# You can easily add more players here!
PLAYER_SYMBOLS: list[tuple[str, str]] = [
    ("X", "Player 1"),
    ("O", "Player 2"),
]

# Empty cell representation
EMPTY_CELL: str = " "
