"""
Game logic for detecting wins and ties in Connect 4.
"""

from src.game.board import Board
from src.game.player import Player


class GameLogic:
    """
    Handles game rules and win detection.
    """

    def __init__(self, board: Board, win_length: int) -> None:
        """
        Initialize game logic.

        Args:
            board: The game board
            win_length: Number of consecutive pieces needed to win
        """

        self.board = board
        self.win_length = win_length

    def check_winner(self, row: int, col: int) -> bool:
        """
        Check if the last move at (row, col) resulted in a win.

        Checks all 4 directions: horizontal, vertical, and both diagonals.

        Args:
            row: Row of the last placed piece
            col: Column of the last placed piece

        Returns:
            True if there's a winner, False otherwise
        """

        player = self.board.get_cell(row, col)
        if player is None:
            return False

        # Four directions to check: horizontal, vertical, diagonal \, diagonal /
        directions = [
            (0, 1),  # Horizontal
            (1, 0),  # Vertical
            (1, 1),  # Diagonal \
            (1, -1),  # Diagonal /
        ]

        for dx, dy in directions:
            count = 1  # Count the piece we just placed

            # Count in positive direction
            count += self._count_direction(row, col, dx, dy, player)

            # Count in negative direction
            count += self._count_direction(row, col, -dx, -dy, player)

            if count >= self.win_length:
                return True

        return False

    def _count_direction(self, row: int, col: int, dx: int, dy: int, player: Player) -> int:
        """
        Count consecutive pieces in one direction.

        Args:
            row: Starting row
            col: Starting column
            dx: Row direction (-1, 0, or 1)
            dy: Column direction (-1, 0, or 1)
            player: Player to match

        Returns:
            Number of consecutive pieces found in this direction
        """

        count = 0
        current_row = row + dx
        current_col = col + dy

        while (
            0 <= current_row < self.board.rows
            and 0 <= current_col < self.board.cols
            and self.board.get_cell(current_row, current_col) == player
        ):
            count += 1
            current_row += dx
            current_col += dy

        return count

    def is_tie(self) -> bool:
        """
        Check if the game is a tie (board full, no winner).

        Returns:
            True if board is full, False otherwise
        """

        return self.board.is_full()
