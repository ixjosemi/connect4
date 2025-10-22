"""Board logic for Connect 4 with gravity simulation."""

from typing import Optional
from src.game.player import Player


class Board:
    """
    Represents the Connect 4 game board.

    The board uses gravity - pieces fall to the lowest available position
    in the selected column.
    """

    def __init__(self, rows: int, cols: int) -> None:
        """
        Initialize an empty board.

        Args:
            rows: Number of rows in the board
            cols: Number of columns in the board
        """

        self.rows = rows
        self.cols = cols
        # None represents empty cells
        # Player objects represent filled cells
        self.grid: list[list[Optional[Player]]] = [
            [None for _ in range(cols)] for _ in range(rows)
        ]

        """
        The code above is a simplified version of the code below:
        
        for row in range(rows):
            for col in range(cols):
                self.grid[row][col] = None
        """

    def drop_piece(self, col: int, player: Player) -> Optional[int]:
        """
        Drop a piece in the specified column (with gravity).

        Args:
            col: Column index (0-based)
            player: Player making the move

        Returns:
            Row index where the piece landed, or None if column is full
        """

        # Check from bottom to top for first empty cell
        for row in range(self.rows - 1, -1, -1):
            if self.grid[row][col] is None:
                self.grid[row][col] = player
                return row

        return None  # Column is full

    def is_column_full(self, col: int) -> bool:
        """
        Check if a column is full.

        Args:
            col: Column index (0-based)

        Returns:
            True if column is full, False otherwise
        """

        return self.grid[0][col] is not None

    def is_full(self) -> bool:
        """
        Check if the entire board is full (tie condition).

        Returns:
            True if board is completely full, False otherwise
        """

        return all(self.grid[0][col] is not None for col in range(self.cols))

    def get_cell(self, row: int, col: int) -> Optional[Player]:
        """
        Get the player at a specific cell.

        Args:
            row: Row index (0-based)
            col: Column index (0-based)

        Returns:
            Player object if cell is occupied, None if empty
        """

        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None
