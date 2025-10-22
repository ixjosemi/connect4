"""Quick visual test of the UI."""

import sys
from pathlib import Path

# Add parent directory to path to import src modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.game.board import Board
from src.game.player import Player
from src.ui.console_ui import ConsoleUI


def test_visual():
    """Test visual rendering of the board."""
    board = Board(6, 7)
    ui = ConsoleUI()
    p1 = Player("X", "Jugador 1")
    p2 = Player("O", "Jugador 2")

    # Create a sample game state
    board.drop_piece(3, p1)
    board.drop_piece(3, p2)
    board.drop_piece(3, p1)
    board.drop_piece(2, p2)
    board.drop_piece(4, p1)
    board.drop_piece(2, p1)
    board.drop_piece(4, p2)

    ui.show_welcome()
    ui.render_board(board)

    print("Visual test - Board should display correctly above ☝️")


if __name__ == "__main__":
    test_visual()
